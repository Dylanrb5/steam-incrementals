"""Project-wide constants: paths, tags of interest, and per-endpoint rate limits."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RAW = DATA / "raw"                 # cached API responses (gzip JSON), never edited by hand
DB_PATH = DATA / "steam_incrementals.sqlite"
OUTPUT = ROOT / "output"           # CSV exports, figures
SNAPSHOT_FILE = RAW / "snapshot.json"  # records when the app list was taken

# Steam store tag ids (from IStoreService/GetTagList) and their names in SteamSpy.
TAGS = {
    "Incremental": 560542,
    "Idler": 615955,
    "Clicker": 379975,  # exists in Steam's tag list but store search currently returns 0 games for it
}

# Minimum seconds between requests, per endpoint. Each endpoint runs in its own worker
# thread, so the combined rate is roughly the sum. Store appdetails is the strictest
# (~200 requests per 5 minutes), so it gets a longer interval.
RATE_LIMITS = {
    "store_search": 1.5,
    "steamspy_tag": 1.0,
    "appdetails": 1.55,
    "appreviews": 1.0,       # currently redirects to the store homepage; replaced by storeitems
    "storeitems": 1.0,       # api.steampowered.com IStoreBrowseService/GetItems, 50 apps per call
    "storetags": 1.0,        # same API, user-tag weights (SteamSpy tags are stale for new games)
    "steamspy_app": 1.0,
    "achievements": 1.0,     # ISteamUserStats/GetGlobalAchievementPercentagesForApp (no key needed)
}

USER_AGENT = "steam-incrementals-research/1.0 (python-requests; non-commercial data analysis)"

# Outcome thresholds (total Steam reviews, all languages, as shown on the store page).
TIERS = [(2000, "breakout"), (500, "hit"), (50, "paid_for_its_month"), (0, "below_50")]
HIT_THRESHOLD = 500

# Success models use only games released at least this long before the snapshot;
# younger games are still accumulating reviews.
MODEL_MIN_AGE_DAYS = 182
