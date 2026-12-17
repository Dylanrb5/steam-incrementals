"""Layer A labels: tone and art-style features from Steam user-tag weights (docs/codebook.md)."""
from __future__ import annotations

import logging
import sqlite3

import pandas as pd

from .config import DB_PATH

log = logging.getLogger(__name__)

TAG_GROUPS: dict[str, list[str]] = {
    "tone_humor": ["Funny", "Comedy", "Memes", "Dark Humor", "Satire"],
    "tone_surreal": ["Surreal", "Psychedelic", "Abstract", "Experimental", "Lovecraftian"],
    "tone_cozy": ["Cozy", "Wholesome", "Cute", "Family Friendly"],
    "tone_dark": ["Dark", "Horror", "Psychological Horror", "Survival Horror", "Gore", "Violent", "Dark Fantasy"],
    "tone_story": ["Story Rich", "Emotional", "Choices Matter", "Multiple Endings"],
    "tone_adult": ["Sexual Content", "Nudity", "Hentai"],
    "art_pixel": ["Pixel Graphics"],
    "art_anime": ["Anime"],
    "art_cartoon": ["Cartoony", "Cartoon"],
    "art_handdrawn": ["Hand-drawn", "Comic Book"],
    "art_minimalist": ["Minimalist"],
    "art_3d": ["3D"],
    "art_realistic": ["Realistic"],
    "art_stylized": ["Stylized"],
    "art_text": ["Text-Based", "Interactive Fiction"],
}


def build_tag_features() -> pd.DataFrame:
    with sqlite3.connect(DB_PATH) as con:
        tags = pd.read_sql("SELECT appid, tag, share FROM tags", con)
        appids = pd.read_sql("SELECT appid FROM games", con)["appid"]
        known = set(pd.read_sql("SELECT DISTINCT tag FROM tags", con)["tag"])

    missing = sorted({t for ts in TAG_GROUPS.values() for t in ts} - known)
    if missing:
        log.info("codebook tags that never appear in the data (ignored): %s", missing)

    wide = tags.pivot_table(index="appid", columns="tag", values="share", aggfunc="sum", fill_value=0.0)
    feats = pd.DataFrame(index=pd.Index(appids, name="appid"))
    for group, members in TAG_GROUPS.items():
        cols = [t for t in members if t in wide.columns]
        score = wide[cols].sum(axis=1) if cols else 0.0
        feats[f"{group}_score"] = pd.Series(score).reindex(feats.index).fillna(0.0)
        feats[f"{group}_flag"] = (feats[f"{group}_score"] > 0).astype(int)
    feats = feats.reset_index()

    with sqlite3.connect(DB_PATH) as con:
        feats.to_sql("tag_features", con, if_exists="replace", index=False)
    flags = feats.filter(like="_flag").mean().sort_values(ascending=False)
    log.info("tag_features written for %d games; share of games flagged:\n%s",
             len(feats), flags.round(3).to_string())
    return feats
