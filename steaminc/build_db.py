"""Step 3: parse the raw cache into SQLite and compute outcome variables.

Tables
  apps      one row per candidate appid, with `status` explaining why it was kept or dropped
  games     the clean analysis set: released apps of type "game", with outcomes
  tags            Steam user tags, long format (appid, tag, weight, rank, share), top 20 per game
  tags_steamspy   SteamSpy tag votes; kept for reference only (stale for games since ~2024)
"""
from __future__ import annotations

import html
import json
import logging
import re
import sqlite3
from datetime import datetime

import numpy as np
import pandas as pd

from .applist import APPLIST_CSV
from .config import DB_PATH, HIT_THRESHOLD, MODEL_MIN_AGE_DAYS, SNAPSHOT_FILE, TIERS
from .fetch import CachedFetcher

log = logging.getLogger(__name__)

EARLY_ACCESS_GENRE_ID = "70"
_TAG_RE = re.compile(r"<[^>]+>")


def _strip_html(text: str | None) -> str:
    if not text:
        return ""
    text = re.sub(r"<br\s*/?>|</p>|</li>", "\n", text)
    return re.sub(r"[ \t]+", " ", html.unescape(_TAG_RE.sub(" ", text))).strip()


def _count_languages(raw: str | None) -> int:
    if not raw:
        return 0
    text = _strip_html(raw).split("languages with full audio support")[0]
    return len([p for p in re.split(r"[,\n]", text.replace("*", "")) if p.strip()])


def _parse_date(raw: str | None) -> pd.Timestamp | None:
    """Steam dates come in several formats ('5 Mar, 2021', 'Mar 5, 2021', 'Q2 2021', '2021')."""
    if not isinstance(raw, str) or not raw.strip():
        return None
    for fmt in ("%d %b, %Y", "%b %d, %Y", "%d %B, %Y", "%B %d, %Y", "%b %Y", "%B %Y"):
        try:
            return pd.Timestamp(datetime.strptime(raw.strip(), fmt))
        except ValueError:
            continue
    return None


def _owners_bounds(raw: str | None) -> tuple[float, float]:
    try:
        lo, hi = (int(x.replace(",", "")) for x in raw.split(".."))
        return lo, hi
    except (AttributeError, ValueError):
        return np.nan, np.nan


def _parse_store(appid: int, payload: dict) -> dict:
    entry = payload.get(str(appid), {})
    if not entry.get("success"):
        return {"store_ok": False}
    d = entry["data"]
    price = d.get("price_overview") or {}
    rd = d.get("release_date") or {}
    return {
        "store_ok": True,
        "name": d.get("name"),
        "type": d.get("type"),
        "store_appid": d.get("steam_appid"),
        "coming_soon": bool(rd.get("coming_soon")),
        "release_date_raw": rd.get("date"),
        "is_free": bool(d.get("is_free")),
        # initial = list price before any current discount; this is what we analyse
        "price_usd": price.get("initial", 0) / 100 if price else (0.0 if d.get("is_free") else np.nan),
        "price_currency": price.get("currency"),
        "early_access": any(g.get("id") == EARLY_ACCESS_GENRE_ID for g in d.get("genres", [])),
        "has_demo": bool(d.get("demos")),
        "n_languages": _count_languages(d.get("supported_languages")),
        "short_description": _strip_html(d.get("short_description")),
        "about_text": _strip_html(d.get("about_the_game")),
        "developers": "; ".join(d.get("developers") or []),
        "publishers": "; ".join(p for p in (d.get("publishers") or []) if p),
        "header_image": d.get("header_image"),
        "n_screenshots": len(d.get("screenshots") or []),
        "n_movies": len(d.get("movies") or []),
        "n_achievements": (d.get("achievements") or {}).get("total", 0),
        "n_dlc": len(d.get("dlc") or []),
        "genres": "; ".join(g["description"] for g in d.get("genres", [])),
        "categories": "; ".join(c["description"] for c in d.get("categories", [])),
        "required_age": d.get("required_age"),
        "adult_content": any(i in (d.get("content_descriptors") or {}).get("ids", []) for i in (3, 4)),
    }


def _parse_reviews(item: dict) -> dict:
    """Review totals from IStoreBrowseService/GetItems (the store's displayed summary).

    summary_filtered covers all languages. Unless the developer opted in
    (counts_all_purchases), it counts Steam purchasers only, not key activations.
    """
    r = item.get("reviews") or {}
    s = r.get("summary_filtered") or {}
    total = s.get("review_count")
    return {
        "reviews_ok": total is not None,
        "total_reviews": total,
        "pct_positive": s.get("percent_positive") if total else np.nan,
        "review_score_desc": s.get("review_score_label"),
        "reviews_count_all_purchases": bool(r.get("counts_all_purchases")),
    }


def _parse_steamspy(payload: dict) -> tuple[dict, dict]:
    tags = payload.get("tags") or {}
    if isinstance(tags, list):  # SteamSpy returns [] instead of {} when a game has no tags
        tags = {}
    lo, hi = _owners_bounds(payload.get("owners"))
    spy_reviews = (payload.get("positive") or 0) + (payload.get("negative") or 0)
    return {"owners_range": payload.get("owners"), "owners_low": lo, "owners_high": hi,
            "n_tags": len(tags), "spy_reviews": spy_reviews}, tags  # spy_reviews: cross-check only


def _tier(n: float) -> str | None:
    if pd.isna(n):
        return None
    return next(label for threshold, label in TIERS if n >= threshold)


def add_outcomes(games: pd.DataFrame, snapshot: pd.Timestamp) -> pd.DataFrame:
    """Age-adjusted success = residual of log1p(reviews) after release-year fixed effects.

    With one dummy per year, the OLS residual is simply log1p(reviews) minus the mean
    log1p(reviews) of games released the same year. 0 = typical for its year; +1 means
    about e (2.7x) more reviews than a typical same-year game.
    """
    g = games.copy()
    g["age_days"] = (snapshot - g["release_date"]).dt.days
    g["log_reviews"] = np.log1p(g["total_reviews"])
    g["success"] = g["log_reviews"] - g.groupby("release_year")["log_reviews"].transform("mean")
    g["reviews_per_month"] = g["total_reviews"] / (g["age_days"].clip(lower=30) / 30.44)
    g["tier"] = g["total_reviews"].map(_tier)
    g["paid_for_its_month"] = g["total_reviews"] >= 50
    g["hit"] = g["total_reviews"] >= HIT_THRESHOLD
    g["breakout"] = g["total_reviews"] >= 2000
    # Games younger than this are still accumulating reviews: they count toward supply
    # but are left out of success models.
    g["in_model_set"] = g["age_days"] >= MODEL_MIN_AGE_DAYS
    return g


def _parse_storetags(item: dict, names: dict[int, str]) -> list[tuple[str, int]]:
    tags = [(names.get(t["tagid"], f"tag_{t['tagid']}"), t.get("weight", 0)) for t in item.get("tags", [])]
    return sorted(tags, key=lambda kv: -kv[1])


def build_database() -> None:
    snapshot = pd.Timestamp(json.loads(SNAPSHOT_FILE.read_text())["snapshot_utc"]).tz_localize(None)
    applist = pd.read_csv(APPLIST_CSV)
    store, reviews, spy, stags = (CachedFetcher(e) for e in
                                  ("appdetails", "storeitems", "steamspy_app", "storetags"))
    from .details import fetch_tag_names
    tag_names = fetch_tag_names()

    rows, tag_rows, spy_tag_rows = [], [], []
    for appid, source in zip(applist["appid"], applist["source"]):
        row = {"appid": int(appid), "found_via": source}
        row["store_fetched"] = store.has(appid)
        if row["store_fetched"]:
            row.update(_parse_store(appid, store.load(appid)))
        if reviews.has(appid):
            row.update(_parse_reviews(reviews.load(appid)))
        if spy.has(appid):
            info, tags = _parse_steamspy(spy.load(appid))
            row.update(info)
            ranked = sorted(tags.items(), key=lambda kv: -kv[1])
            spy_tag_rows += [{"appid": int(appid), "tag": t, "votes": v, "rank": i + 1}
                             for i, (t, v) in enumerate(ranked)]
        if stags.has(appid):
            ranked = _parse_storetags(stags.load(appid), tag_names)
            total = sum(w for _, w in ranked) or 1
            tag_rows += [{"appid": int(appid), "tag": t, "weight": w, "rank": i + 1, "share": w / total}
                         for i, (t, w) in enumerate(ranked)]
            row["n_steam_tags"] = len(ranked)
        rows.append(row)

    apps = pd.DataFrame(rows)
    apps["release_date"] = apps["release_date_raw"].map(_parse_date)
    apps["release_date"] = pd.to_datetime(apps["release_date"])
    apps["release_year"] = apps["release_date"].dt.year

    def status(r) -> str:
        if not r.get("store_fetched"):
            return "not_fetched"
        if not r.get("store_ok"):
            return "store_unavailable"     # delisted, region-locked or removed
        if r["type"] != "game":
            return f"type_{r['type']}"
        if r["coming_soon"]:
            return "unreleased"
        if pd.isna(r["release_date"]) or r["release_date"] > snapshot:
            return "bad_release_date"
        if r.get("store_appid") not in (None, r["appid"]) and not pd.isna(r.get("store_appid")):
            return "redirected_appid"      # appid now points at a different store page
        if not r.get("reviews_ok"):
            return "no_review_data"
        return "ok"

    apps["status"] = apps.apply(status, axis=1)
    games = add_outcomes(apps[apps["status"] == "ok"].copy(), snapshot)
    tags = pd.DataFrame(tag_rows)
    tags = tags[tags["appid"].isin(games["appid"])]
    spy_tags = pd.DataFrame(spy_tag_rows)
    spy_tags = spy_tags[spy_tags["appid"].isin(games["appid"])]

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as con:
        apps.drop(columns=["about_text"]).to_sql("apps", con, if_exists="replace", index=False)
        games.to_sql("games", con, if_exists="replace", index=False)
        tags.to_sql("tags", con, if_exists="replace", index=False)
        con.execute("CREATE INDEX IF NOT EXISTS ix_tags_appid ON tags(appid)")
        con.execute("CREATE INDEX IF NOT EXISTS ix_tags_tag ON tags(tag)")
        spy_tags.to_sql("tags_steamspy", con, if_exists="replace", index=False)
    log.info("SQLite written to %s: %d apps, %d games, %d tag rows",
             DB_PATH, len(apps), len(games), len(tags))
    log.info("status counts:\n%s", apps["status"].value_counts().to_string())
