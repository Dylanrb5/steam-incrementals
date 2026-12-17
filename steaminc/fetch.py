"""Cached, rate-limited HTTP fetching.

Every successful response is stored as gzip JSON under data/raw/<endpoint>/<key>.json.gz.
A cached key is never requested again, which makes every collection step resumable:
kill the process at any point and rerun it to continue where it stopped.
"""
from __future__ import annotations

import gzip
import json
import logging
import os
import threading
import time
from pathlib import Path
from typing import Any, Callable

import requests

from .config import RATE_LIMITS, RAW, USER_AGENT

log = logging.getLogger(__name__)


class ThrottledError(Exception):
    """Raised when the server signals rate limiting (HTTP 429, or a null body)."""


class CachedFetcher:
    """Fetch JSON for one endpoint, with a disk cache, a minimum interval and backoff."""

    def __init__(self, endpoint: str, max_retries: int = 8):
        self.endpoint = endpoint
        self.interval = RATE_LIMITS[endpoint]
        self.max_retries = max_retries
        self.cache_dir = RAW / endpoint
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.session = requests.Session()
        self.session.headers["User-Agent"] = USER_AGENT
        self._last = 0.0
        self._lock = threading.Lock()

    # -- cache -------------------------------------------------------------
    def path(self, key: str | int) -> Path:
        return self.cache_dir / f"{key}.json.gz"

    def has(self, key: str | int) -> bool:
        return self.path(key).exists()

    def load(self, key: str | int) -> Any:
        with gzip.open(self.path(key), "rt", encoding="utf-8") as f:
            return json.load(f)

    def save(self, key: str | int, data: Any) -> None:
        target = self.path(key)
        tmp = target.with_suffix(".tmp")
        with gzip.open(tmp, "wt", encoding="utf-8") as f:
            json.dump(data, f)
        os.replace(tmp, target)  # atomic: a crash never leaves a half-written cache file

    # -- network -----------------------------------------------------------
    def _wait_turn(self) -> None:
        with self._lock:
            delay = self._last + self.interval - time.monotonic()
            if delay > 0:
                time.sleep(delay)
            self._last = time.monotonic()

    def get(
        self,
        key: str | int,
        url: str,
        params: dict | None = None,
        validate: Callable[[Any], bool] | None = None,
        cache: bool = True,
    ) -> Any:
        """Return the cached JSON for `key`, fetching and caching it first if needed.

        `validate` can reject a 200 response that is really a soft rate limit; it is
        then retried with backoff instead of being cached. With cache=False the caller
        saves the result itself (used for batched endpoints, cached per appid).
        """
        if cache and self.has(key):
            return self.load(key)

        backoff = 15.0
        for attempt in range(1, self.max_retries + 1):
            self._wait_turn()
            try:
                r = self.session.get(url, params=params, timeout=60)
                if r.status_code in (429, 503):
                    raise ThrottledError(f"HTTP {r.status_code}")
                r.raise_for_status()
                data = r.json()
                if data is None or (validate and not validate(data)):
                    raise ThrottledError("empty or invalid body")
            except ThrottledError as e:
                log.warning("%s %s throttled (%s); sleeping %.0fs", self.endpoint, key, e, backoff)
                time.sleep(backoff)
                backoff = min(backoff * 2, 600)
                continue
            except (requests.RequestException, ValueError) as e:
                log.warning("%s %s error on attempt %d: %s", self.endpoint, key, attempt, e)
                time.sleep(min(5 * attempt, 60))
                continue
            if cache:
                self.save(key, data)
            return data
        raise RuntimeError(f"{self.endpoint} {key}: gave up after {self.max_retries} attempts")
