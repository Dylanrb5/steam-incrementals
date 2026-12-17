# What predicts success for incremental / idle games on Steam?

I noticed a wave of 3D incrementals on Steam recently, all of them very popular with lots of sales. Some are genuinely well made and well designed, but some are just low-effort cash grabs (and thus also extremely profitable? But I would never do such a thing, if I were to hypothetically make an incremental game). 
For no particular reason, I was curious to see if there were any gaps in themes or concepts that haven't been done as much but are well received (and also themes that are saturated) and if there was anything in these games that is a good predictor of success (success = more Steam reviews, basically). I was also specifically wondering if there was any lack of funny incrementals or surreal ones.

-
-
-

<!-- A reproducible data analysis of every Steam game tagged **Incremental**, **Idler** or **Clicker**.
It asks which features go with commercial success and which themes, tones and aesthetics
are undersupplied relative to how well they perform. -->

Tools: Python (requests, pandas, statsmodels, matplotlib) and SQLite. No paid APIs, and no scraping of SteamDB.

> **Results** (snapshot 2026-12-15):
>
> * **[report.md](report.md):** the whole genre. Price, a demo and localization predict success far more than theme does. Having a distinct tone is better than having none, but humor isn't undersupplied.
> * **[report_3d_2026.md](report_3d_2026.md):** 3D games released in 2026. Their edge is almost entirely an October–December wave of paid ($5–$10), funny or dark games, which produced 11 of Q4's 15 breakouts.
> * **[report_3d_mechanics.md](report_3d_mechanics.md):** shows what those 3D games are made of. The winners mostly share one recipe: clear a finite pile with an escalating tool ladder. Hand codes for all 186 games show the pile and co-op are what matter (the tool ladder and automation add nothing on top), though both overlap with polish. The number of systems doesn't matter.
> * **[report_3d_game_loops.md](report_3d_game_loops.md):** full loops and upgrade lists for 14 popular 3D incrementals, from wikis and guides. All of them share one backbone (pile, carry, sink, upgrade, automate); feature matrices show what differs. A random comparison set of 20 low-review games of the same format shows the hits are not clearly more complex once both sets come from the same kind of source. The one lead is a visible tool ladder (86% of hits vs 35%). [The hits' own reviews](report_3d_game_loops.md#what-the-hits-reviews-complain-about) mostly complain about content running out before the pile does, and about upgrades that stop mattering.

## Rerun from scratch

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

python -m steaminc applist   # ~7 min: candidate appids from SteamSpy + Steam store search
python -m steaminc details   # ~6-7 h: per-game details (resumable; rerun to continue)
python -m steaminc build     # seconds: raw cache -> data/steam_incrementals.sqlite
python -m steaminc summary   # Phase 1 summary + output/phase1_reviews.png
```

`python -m steaminc collect` runs the first three steps in order.

Phase 2 (labels; definitions in [docs/codebook.md](docs/codebook.md)):

```powershell
python -m steaminc features      # tag-based tone / art-style scores for every game
python -m steaminc label-batch   # next 25 sample games + header-image contact sheet
python -m steaminc label-check   # validate labels/labels.csv
```

Phase 3 (analysis; about 1 minute):

```powershell
python -m steaminc analyze       # tables -> output/*.csv, charts -> output/figures/, numbers -> output/results.json
python -m steaminc deepdive-3d   # 3D games released in 2026 -> output/deepdive_3d/ (see report_3d_2026.md)
python -m steaminc mechanics     # store-page mechanics + achievement completion for those games (see report_3d_mechanics.md)
python -m steaminc matrix        # feature / upgrade matrices from hand codes in labels/ (see report_3d_game_loops.md)
```

`report.md` is written by hand from those outputs. Rerunning `analyze` regenerates every number and chart it cites. Bootstraps and CV folds use fixed seeds, so reruns are identical.

The hand labels in `labels/labels.csv` are the only part done "manually", so they're committed with the code.
They cover a stratified sample: every game with 50+ reviews, plus the under-50 games in a random 2,000. Analyses reweight them to represent the whole market (see the codebook).

Every API response is cached as gzip JSON under `data/raw/<endpoint>/`. Nothing that is already cached is requested again, so you can interrupt any step and rerun it to continue.
Delete `data/raw/` to take a fresh snapshot. The snapshot date is recorded in `data/raw/snapshot.json`.

## Data sources

| Endpoint | Used for | Rate |
|---|---|---|
| Steam store search `store.steampowered.com/search/results/?tags=<id>&category1=998` | the full list of games for each tag | 1 per 1.5 s |
| SteamSpy `api.php?request=tag` | merged into the list (adds nothing new, see below) | 1/s |
| Steam store `api/appdetails` | release date, price, Early Access, demo, languages, descriptions, developer, publisher, media counts, achievements, DLC | 1 per 1.55 s (~200 per 5 min limit) |
| Steam Web API `IStoreBrowseService/GetItems` | total reviews and percent positive | 1/s, 50 apps per call |
| Steam Web API `IStoreBrowseService/GetItems` (tags) | user-tag weights, top 20 per game | 1/s, 50 apps per call |
| SteamSpy `api.php?request=appdetails` | owner range; tag votes kept for reference only | 1/s |
| Steam Web API `ISteamUserStats/GetGlobalAchievementPercentagesForApp` | share of players unlocking each achievement (mechanics deep dive only; no key) | 1/s |

Each endpoint runs in its own thread with its own minimum interval. HTTP 429 and 503
responses trigger exponential backoff (15 s doubling, up to 10 min).

### Deviations from the original plan (and why)

* **The app list comes from Steam store search instead of SteamSpy.** SteamSpy `request=tag` returns only a small, popular slice: 0 games for "Incremental", 74 for "Idler" and 23 for "Clicker".
  Building the dataset from that would leave out pretty much every game that flopped.
  Steam's own store search lists about 11.5k Incremental and 8.8k Idler games (games only).
  Steam's tag list still has a "Clicker" tag (id 379975), but for some reason store search returns no games for it.
  The SteamSpy lists are still merged in and are fully covered by store search.
* **Review totals come from `IStoreBrowseService/GetItems`, not `store/appreviews`.**
  On 2026-12-14 the appreviews endpoint redirected every request (302) to the store homepage.
  GetItems is Steam's official Web API, needs no key and returns the review summary the store page shows.
  For most games that summary counts reviews from Steam purchasers only, not key activations,
  unless the developer opted in (`reviews_count_all_purchases`). Percent positive is a whole number.
  It is cross-checked against SteamSpy's positive+negative counts in the summary.
* **Tags come from `GetItems` instead of SteamSpy** SteamSpy has stopped updating newer games:
  83% of 2025–26 releases have no SteamSpy tags (Bongo Cat, with 119k reviews, shows no tags
  and "0–20k owners"). Steam's own tag weights exist for every game and rank tags the same way
  as SteamSpy votes, at about 1.25× the scale. Features use each tag's share of a game's total weight, so the scale doesn't matter.
  Owner ranges are unreliable for new games and are not used.
* SteamSpy playtime fields are ignored, since they're all zero.
* **Success models use games released at least 182 days before the snapshot** (6,790 of 9,955).
  Younger games still count toward supply.

## Outcome variables

| Column | Definition |
|---|---|
| `total_reviews` | Store review count, all languages |
| `success` | **Main continuous outcome.** `log1p(total_reviews)` minus the mean `log1p(total_reviews)` of games released in the same calendar year, i.e. the residual from a regression on release-year fixed effects. 0 = typical for its year; +1 ≈ 2.7× the reviews of a typical same-year game. |
| `tier` | `below_50`, `paid_for_its_month` (50+), `hit` (500+), `breakout` (2,000+) |
| `paid_for_its_month`, `hit`, `breakout` | Booleans at 50, 500 and 2,000 reviews |
| `reviews_per_month` | Reviews ÷ months since launch. Kept for sensitivity checks only. |

**Why a year-residual instead of reviews per month?** Steam reviews are heavily front-loaded:
most arrive in a game's first weeks. Dividing by age assumes a constant rate, so it punishes older games for months in which almost nobody reviews anything.
Year fixed effects make no assumption about how reviews accrue over time. They also absorb era effects:
Steam's audience, review prompts and the number of competing releases all changed year to year.
Log scale keeps a handful of mega-hits from dominating. The downside is that games released in the last few months get compared with games from earlier in the same year, so very recent games are flagged (`age_days`) and treated with care.

## Database (`data/steam_incrementals.sqlite`)

* `apps`: every candidate appid, with a `status` column explaining why it was kept or dropped
  (`ok`, `type_dlc`, `unreleased`, `store_unavailable`, ...)
* `games`: the analysis set (released, type `game`), with all features and outcomes
* `tags`: Steam user tags in long format (`appid, tag, weight, rank, share`); `tags_steamspy` keeps SteamSpy's votes for reference
* `tag_features`: tag-based tone and art-style scores and flags (Phase 2 layer A)

## Layout

```
steaminc/
  config.py     paths, tag ids, rate limits, tier thresholds
  fetch.py      cached, rate-limited, resumable HTTP client
  applist.py    step 1: candidate appids
  details.py    step 2: per-game endpoints, one thread each
  build_db.py   step 3: parse raw JSON -> SQLite, outcomes
  summary.py    Phase 1 checkpoint report
  features.py   Phase 2 layer A: tag-based tone / art features
  labeling.py   Phase 2 layer B: stratified sample, batches, contact sheets, validation
  analysis.py   Phase 3: grid, opportunity score, regressions, humor/surreal test, charts
  deepdive_3d.py  3D games released in 2026, compared within release month
  mechanics.py  store-page mechanic flags and achievement completion for 2026 3D games
  mechanics_matrix.py  feature / upgrade-parameter matrices for 14 researched 3D games, plus a 20-game low-review comparison
docs/codebook.md  label definitions and sampling design
labels/         hand labels (labels.csv), contact sheets, 3D mechanics hand codes
data/           raw cache, SQLite, logs (git-ignored)
output/         figures and CSV exports (3D deep dives in output/deepdive_3d/)
report.md       findings, charts and caveats
report_3d_2026.md       3D games released in 2026
report_3d_mechanics.md  mechanics of the top 2026 3D games, and complexity vs sales
report_3d_game_loops.md game loops, upgrade lists and feature matrices for 14 3D games, vs 20 low-review games
```