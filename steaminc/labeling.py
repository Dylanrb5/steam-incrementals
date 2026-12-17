"""Layer B labels: tooling for hand-labeling games in resumable batches.

    python -m steaminc label-batch [--size 25]   # show the next unlabeled batch + image contact sheet
    python -m steaminc label-check               # validate labels/labels.csv against the codebook

Sampling (stratified, see docs/codebook.md):
  stratum "50plus":  every game with 50+ reviews (all of them are labeled)
  stratum "under50": games with <50 reviews that fall in a random 2,000 drawn from all games
Unlabeled sample games are served in a fixed random order (seed 43), so whatever has been
labeled so far is a random sample *within each stratum*. Analyses reweight each labeled
game by (games in stratum) / (labeled games in stratum); see `stratum_weights`.
Progress lives in labels/labels.csv: append rows after each batch and the next call picks
up where it stopped.
"""
from __future__ import annotations

import logging
import sqlite3
import time

import numpy as np
import pandas as pd
import requests
from PIL import Image, ImageDraw

from .config import DB_PATH, ROOT, USER_AGENT

log = logging.getLogger(__name__)

LABELS_DIR = ROOT / "labels"
LABELS_CSV = LABELS_DIR / "labels.csv"
SHEETS_DIR = LABELS_DIR / "sheets"
IMAGES_DIR = ROOT / "data" / "header_images"
ORDER_SEED = 42          # draws the random 2,000
BATCH_ORDER_SEED = 43    # order in which sample games are served for labeling
RANDOM_SAMPLE_SIZE = 2000
STRATUM_THRESHOLD = 50   # reviews

LABEL_COLUMNS = ["appid", "name", "genre_fit", "theme", "tone", "art_style", "text_based",
                 "desktop_idler", "fanservice", "steam_item_farm", "confidence", "note"]
ALLOWED = {
    "theme": {"fantasy", "scifi_space", "cosmic_science", "business_money", "everyday_life",
              "nature_animals", "food_cooking", "horror_occult", "history_myth", "internet_meme",
              "fanservice", "abstract", "other"},
    "tone": {"humorous", "surreal", "cozy", "dark", "earnest", "neutral"},
    "art_style": {"pixel", "cartoon_2d", "anime", "painterly", "3d", "realistic",
                  "minimalist_ui", "mixed_other"},
    "genre_fit": {"core", "partial", "none"},
    "text_based": {0, 1}, "desktop_idler": {0, 1}, "fanservice": {0, 1}, "steam_item_farm": {0, 1},
    "confidence": {"high", "medium", "low"},
}


def labeling_order() -> pd.DataFrame:
    """All games, with sample membership, stratum and the order to label sample games in."""
    with sqlite3.connect(DB_PATH) as con:
        games = pd.read_sql("SELECT appid, name, short_description, header_image, total_reviews "
                            "FROM games", con)
        tags = pd.read_sql("SELECT appid, tag FROM tags WHERE rank <= 12 ORDER BY appid, rank", con)
    games = games.sort_values("appid").reset_index(drop=True)
    random_pos = np.random.default_rng(ORDER_SEED).permutation(len(games))
    games["stratum"] = np.where(games["total_reviews"] >= STRATUM_THRESHOLD, "50plus", "under50")
    games["in_sample"] = (games["stratum"] == "50plus") | (random_pos < RANDOM_SAMPLE_SIZE)
    games["order"] = np.random.default_rng(BATCH_ORDER_SEED).permutation(len(games))
    top = tags.groupby("appid")["tag"].agg(", ".join).rename("top_tags")
    return games.join(top, on="appid").sort_values("order").reset_index(drop=True)


def stratum_weights(labels: pd.DataFrame) -> pd.Series:
    """Weight per labeled appid so weighted labeled games represent all games.

    Within each stratum the labeled games are a random sample, so each one stands for
    (games in stratum) / (labeled games in stratum) games.
    """
    order = labeling_order().set_index("appid")
    strata = order.loc[labels["appid"], "stratum"]
    population = order["stratum"].value_counts()
    labeled = strata.value_counts()
    return pd.Series((population[strata] / labeled[strata]).values, index=labels["appid"].values,
                     name="weight")


def load_labels() -> pd.DataFrame:
    if LABELS_CSV.exists():
        return pd.read_csv(LABELS_CSV)
    return pd.DataFrame(columns=LABEL_COLUMNS)


def _download(appid: int, url: str, session: requests.Session) -> Image.Image | None:
    path = IMAGES_DIR / f"{appid}.jpg"
    if not path.exists():
        try:
            r = session.get(url, timeout=30)
            r.raise_for_status()
            path.write_bytes(r.content)
            time.sleep(0.3)
        except requests.RequestException as e:
            log.warning("header image %s failed: %s", appid, e)
            return None
    try:
        return Image.open(path).convert("RGB")
    except OSError:
        return None


def _contact_sheet(batch: pd.DataFrame, index: int) -> str:
    """Grid of header images, each captioned with its batch position and appid."""
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    SHEETS_DIR.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers["User-Agent"] = USER_AGENT
    w, h, cap, cols = 368, 172, 22, 5
    rows = -(-len(batch) // cols)
    sheet = Image.new("RGB", (cols * w, rows * (h + cap)), "white")
    draw = ImageDraw.Draw(sheet)
    for i, g in enumerate(batch.itertuples()):
        x, y = (i % cols) * w, (i // cols) * (h + cap)
        img = _download(g.appid, g.header_image, session) if isinstance(g.header_image, str) else None
        if img:
            sheet.paste(img.resize((w - 4, h)), (x + 2, y + cap))
        draw.text((x + 4, y + 4), f"#{i + 1}  {g.appid}  {str(g.name)[:34]}", fill="black")
    path = SHEETS_DIR / f"from_{index + 1:05d}.png"
    sheet.save(path)
    return str(path)


def show_next_batch(size: int = 25) -> None:
    order = labeling_order()
    done = set(load_labels()["appid"].astype(int))
    sample = order[order["in_sample"]]
    todo = sample[~sample["appid"].isin(done)]
    if todo.empty:
        print("Every sample game is labeled.")
        return
    batch = todo.head(size)
    index = len(done)  # sheets are named by the position of their first game
    print(f"Labeled {len(done):,} of {len(sample):,} sample games. Next {len(batch)} games "
          f"(positions {index + 1}-{index + len(batch)}).\n")
    for i, g in enumerate(batch.itertuples(), 1):
        desc = " ".join(str(g.short_description).split())[:400]
        print(f"#{i} appid={g.appid} | {g.name}\n   tags: {g.top_tags}\n   desc: {desc}\n")
    print("contact sheet:", _contact_sheet(batch, index))


def check_labels() -> pd.DataFrame:
    labels = load_labels()
    problems = []
    if labels["appid"].duplicated().any():
        problems.append(f"duplicate appids: {labels.loc[labels['appid'].duplicated(), 'appid'].tolist()}")
    for col, allowed in ALLOWED.items():
        bad = labels.loc[~labels[col].isin(allowed), ["appid", col]]
        if len(bad):
            problems.append(f"{col}: invalid values {bad.to_dict('records')[:10]}")
    with sqlite3.connect(DB_PATH) as con:
        known = set(pd.read_sql("SELECT appid FROM games", con)["appid"])
    unknown = set(labels["appid"]) - known
    if unknown:
        problems.append(f"appids not in games table: {sorted(unknown)[:10]}")
    print(f"{len(labels):,} labeled games.")
    print("\n".join(problems) if problems else "All labels valid.")
    if len(labels):
        for col in ("genre_fit", "theme", "tone", "art_style"):
            print(f"\n{labels[col].value_counts().to_string()}")
    return labels
