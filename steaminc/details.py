"""Step 2: fetch per-game details from three endpoints.

Each endpoint has its own worker thread and its own rate limit, so the slow one
(store appdetails) does not hold up the others. Everything is cached, so rerunning
only fetches what is still missing.
"""
from __future__ import annotations

import json
import logging
import threading
import time

import pandas as pd

from .applist import APPLIST_CSV
from .fetch import CachedFetcher

log = logging.getLogger(__name__)

ENDPOINTS = {
    "appdetails": (
        "https://store.steampowered.com/api/appdetails",
        lambda a: {"appids": a, "cc": "us", "l": "english"},
        lambda d: isinstance(d, dict) and len(d) == 1,
    ),
    "appreviews": (
        "https://store.steampowered.com/appreviews/{appid}",
        lambda a: {"json": 1, "language": "all", "purchase_type": "all", "num_per_page": 0},
        lambda d: isinstance(d, dict) and "success" in d,
    ),
    "steamspy_app": (
        "https://steamspy.com/api.php",
        lambda a: {"request": "appdetails", "appid": a},
        lambda d: isinstance(d, dict) and "appid" in d,
    ),
}


def _worker(endpoint: str, appids: list[int], failures: dict) -> None:
    url, params, validate = ENDPOINTS[endpoint]
    fetcher = CachedFetcher(endpoint)
    todo = [a for a in appids if not fetcher.has(a)]
    log.info("%s: %d cached, %d to fetch", endpoint, len(appids) - len(todo), len(todo))
    t0 = time.monotonic()
    for i, appid in enumerate(todo, 1):
        try:
            fetcher.get(appid, url.format(appid=appid), params(appid), validate)
        except RuntimeError as e:
            failures.setdefault(endpoint, []).append(appid)
            log.error("%s", e)
        if i % 250 == 0 or i == len(todo):
            rate = i / (time.monotonic() - t0)
            log.info("%s: %d/%d done, %.2f req/s, ~%.0f min left",
                     endpoint, i, len(todo), rate, (len(todo) - i) / rate / 60)


STOREITEMS_URL = "https://api.steampowered.com/IStoreBrowseService/GetItems/v1/"
STOREITEMS_BATCH = 50


# Batched IStoreBrowseService/GetItems endpoints: cache name -> data_request.
#   storeitems: review totals. Replaces store appreviews, which redirected every request
#               to the store homepage (observed 2026-12-14).
#   storetags:  user-tag weights (top 20). Replaces SteamSpy tags, which are missing for
#               most games released since 2024 (SteamSpy no longer updates them).
BATCHED = {
    "storeitems": {"include_reviews": True},
    "storetags": {"include_tag_count": 20},
}


def _batched_worker(endpoint: str, appids: list[int], failures: dict) -> None:
    """Fetch from the official Steam Web API, 50 apps per request.

    Each app's item is cached as its own file, so the cache has the same shape as the
    per-app endpoints. Apps missing from a response are cached as {} so they are not
    requested again.
    """
    fetcher = CachedFetcher(endpoint)
    todo = [a for a in appids if not fetcher.has(a)]
    log.info("%s: %d cached, %d to fetch", endpoint, len(appids) - len(todo), len(todo))
    for i in range(0, len(todo), STOREITEMS_BATCH):
        batch = todo[i:i + STOREITEMS_BATCH]
        query = {"ids": [{"appid": a} for a in batch],
                 "context": {"language": "english", "country_code": "US"},
                 "data_request": BATCHED[endpoint]}
        try:
            data = fetcher.get(f"batch_{batch[0]}", STOREITEMS_URL,
                               {"input_json": json.dumps(query)},
                               validate=lambda d: "store_items" in d.get("response", {}),
                               cache=False)
        except RuntimeError as e:
            failures.setdefault(endpoint, []).extend(batch)
            log.error("%s", e)
            continue
        items = {it.get("appid"): it for it in data["response"]["store_items"]}
        for a in batch:
            fetcher.save(a, items.get(a, {}))
    log.info("%s: done", endpoint)


TAGLIST_URL = "https://api.steampowered.com/IStoreService/GetTagList/v1/"


def fetch_tag_names() -> dict[int, str]:
    """Steam tag id -> English name (cached)."""
    data = CachedFetcher("storetags").get("_taglist", TAGLIST_URL, {"language": "english"})
    return {t["tagid"]: t["name"] for t in data["response"]["tags"]}


def fetch_details(endpoints: list[str] | None = None) -> dict:
    """Run one worker thread per endpoint. Default: everything except the broken appreviews."""
    appids = pd.read_csv(APPLIST_CSV)["appid"].astype(int).tolist()
    failures: dict[str, list[int]] = {}
    endpoints = endpoints or ["appdetails", "steamspy_app", "storeitems", "storetags"]
    if "storetags" in endpoints:
        fetch_tag_names()
    threads = [
        threading.Thread(target=_batched_worker if ep in BATCHED else _worker,
                         args=(ep, appids, failures), name=ep)
        for ep in endpoints
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    for ep, ids in failures.items():
        log.warning("%s: %d appids failed; rerun to retry them: %s", ep, len(ids), ids[:20])
    return failures
