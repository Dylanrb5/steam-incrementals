"""Step 1: build the list of candidate appids.

Sources, merged and de-duplicated by appid:
  * SteamSpy request=tag for each tag. (It returns only a small top slice, e.g. 74 Idler
    games, so on its own it would be heavily biased toward successful games.)
  * Steam store search filtered to games (category1=998) for each tag id. This is the
    complete list and the main source.
"""
from __future__ import annotations

import json
import logging
import re
from datetime import datetime, timezone

import pandas as pd

from .config import DATA, SNAPSHOT_FILE, TAGS
from .fetch import CachedFetcher

log = logging.getLogger(__name__)

STEAMSPY_URL = "https://steamspy.com/api.php"
SEARCH_URL = "https://store.steampowered.com/search/results/"
PAGE_SIZE = 100
APPLIST_CSV = DATA / "applist.csv"

_ROW_APPIDS = re.compile(r'data-ds-appid="([\d,]+)"')


def _steamspy_tag(fetcher: CachedFetcher, tag: str) -> list[dict]:
    data = fetcher.get(tag, STEAMSPY_URL, {"request": "tag", "tag": tag})
    return [{"appid": int(a), "source": f"steamspy:{tag}"} for a in data]


def _store_search(fetcher: CachedFetcher, tag: str, tagid: int) -> list[dict]:
    rows, start, total = [], 0, None
    while total is None or start < total:
        params = {
            "query": "", "start": start, "count": PAGE_SIZE, "tags": tagid,
            "category1": 998,           # games only (no DLC, soundtracks, demos)
            "infinite": 1, "cc": "us", "l": "english", "ignore_preferences": 1,
        }
        page = fetcher.get(f"{tagid}_{start}", SEARCH_URL, params,
                           validate=lambda d: "results_html" in d)
        total = page["total_count"]
        found = [int(a) for ids in _ROW_APPIDS.findall(page["results_html"]) for a in ids.split(",")]
        rows += [{"appid": a, "source": f"store:{tag}"} for a in found]
        if not found:  # defensive: an empty page means the listing ended early
            log.warning("store search %s: empty page at start=%d of %d", tag, start, total)
            break
        start += PAGE_SIZE
    log.info("store search %s (%d): total_count=%s, collected %d rows", tag, tagid, total, len(rows))
    return rows


def build_applist() -> pd.DataFrame:
    if not SNAPSHOT_FILE.exists():  # date of the first collection run = snapshot date
        SNAPSHOT_FILE.parent.mkdir(parents=True, exist_ok=True)
        SNAPSHOT_FILE.write_text(json.dumps({"snapshot_utc": datetime.now(timezone.utc).isoformat()}))

    spy, search = CachedFetcher("steamspy_tag"), CachedFetcher("store_search")
    rows = []
    for tag, tagid in TAGS.items():
        rows += _steamspy_tag(spy, tag)
        rows += _store_search(search, tag, tagid)

    df = pd.DataFrame(rows)
    applist = (df.groupby("appid")["source"]
                 .agg(lambda s: ";".join(sorted(set(s))))
                 .reset_index())
    applist.to_csv(APPLIST_CSV, index=False)
    log.info("app list: %d raw rows -> %d unique appids", len(df), len(applist))
    for src, n in df.drop_duplicates().groupby("source").size().items():
        log.info("  %-24s %6d", src, n)
    return applist
