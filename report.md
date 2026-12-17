# What predicts success for incremental, idle and clicker games on Steam?

*Snapshot: 15 December 2026. Every Steam game tagged Incremental, Idler or Clicker (9,955 released games).
Code and rerun steps: [README.md](README.md). All numbers come from `python -m steaminc analyze`.
They are stored in [output/results.json](output/results.json) and the CSVs in [output/](output/).*

## The short version

1. **The genre is flooding.** About 3,200 genre games were released in 2026, compared with about 870 in 2025 and 550 in 2024.
   The share of games that reach 500 reviews ("a hit") has fallen from roughly 1 in 4 before 2021 to about 1 in 10.
2. **The biggest measurable levers are business choices, not theme.** Holding everything else fixed:
   * Free-to-play games get about **9× the reviews** of paid games under $5.
   * Paid games at **$5–$20** get about **4×** the reviews of games under $5.
   * A **demo** comes with about **1.6×** the reviews.
   * Each 2.7× increase in **languages** comes with about **1.5×**.
   * Clicker "games" that exist to farm Steam item drops get about **0.46×**.
3. **Theme and art style barely predict success once those levers are controlled.**
   No theme × tone cell has a hit rate that is credibly above the genre average after shrinkage.
   The "opportunities" below are leads worth investigating, not proven gaps.
4. **Humorous and surreal games: the hypothesis is only partly supported.**
   * Humorous games win more than their share of hits: 29% of games produce 35% of hits.
   * Humor is not undersupplied, though. It is one of the three most common tones.
   * Its edge shrinks and loses significance once price, languages and the rest are controlled.
   * Surreal games are genuinely rare (about 4% of releases), and their point estimates are positive.
   * With 58 labeled games, the data cannot tell whether surreal games outperform.
   * What the data does show clearly is that games with **no distinct tone ("neutral") underperform**.

## Data and method in brief

| | |
|---|---|
| Games collected | 9,955 released games tagged Incremental, Idler or Clicker (Steam store search) |
| Reviews, tags, prices | Steam's official store API and Web API (`appdetails`, `IStoreBrowseService/GetItems`) |
| Hand labels | 4,071 games: **all** 2,561 with 50+ reviews plus a random 1,510 of those under 50. Each was labeled for genre fit, theme, tone and art style ([codebook](docs/codebook.md)) |
| Analysis population | Labeled games that really are incremental games: "core" or "partial" fit. About 55% of tagged games. The rest are visual novels, puzzle games and others that carry the tag |
| Outcome set | 1,533 labeled genre games released 6+ months before the snapshot. They represent about 3,050 games and include 356 hits and 124 breakouts |
| Weighting | Under-50 games were sampled at about 1 in 5, so each counts about 4.9×. All rates and models are weighted to represent the whole market |
| Success score | log(1 + reviews) minus the average for the same release year. 0 is typical for its year, and +1 means about 2.7× the reviews |
| Tiers | 50+ reviews: "paid for its month" · 500+: "a hit" · 2,000+: "a breakout" |

**Reviews stand in for sales.** A common rule of thumb puts lifetime sales at 30–60 per review, but the ratio varies a lot between games.
The 50 / 500 / 2,000 tiers map roughly to "covered a month of solo-developer costs", "a real commercial success" and "a top-of-genre release".

## 1. The market

* About 45% of games carrying the three tags are not really incremental games. They are mostly visual novels and puzzle games that use the tag for discoverability.
  The analysis excludes them.
* Among genre games 6+ months old:
  * 37% reached 50 reviews.
  * **11.7% reached 500.**
  * 4.1% reached 2,000.
  * The median game has 26 reviews.
* "Core" incremental games, where the incremental loop is the game, hit at 12.9%. "Partial" games, where it is one system among several, hit at 7.4%.
* The top 30 games collect **48% of all reviews** in the genre. Success is extremely concentrated.

![Releases and hit rate by year](output/figures/releases_and_hit_rate_by_year.png)

Two forces drive the falling line, and the data can't fully separate them:
* **Competition.** Releases more than tripled between 2025 and 2026.
* **Survivorship.** Older games had years to collect reviews, and older failures are more likely to have been delisted.

The age-adjusted success score removes the second effect for comparisons within a year. It cannot remove it for comparisons across years.

### Top 30 games by reviews

The table is exact, because every game with 50+ reviews was labeled. Full table: [output/top30.csv](output/top30.csv).

| # | Game | Year | Reviews | Price | Theme | Tone | Art |
|---|---|---|---|---|---|---|---|
| 1 | Bongo Cat | 2025 | 119,537 | Free | nature/animals | cozy | cartoon 2D |
| 2 | Banana | 2024 | 97,426 | Free | internet meme | humorous | cartoon 2D |
| 3 | Cookie Clicker | 2021 | 89,658 | $4.99 | food | humorous | cartoon 2D |
| 4 | TBH: Task Bar Hero | 2026 | 63,209 | Free | fantasy | cozy | pixel |
| 5 | Clicker Heroes | 2015 | 62,244 | Free | fantasy | humorous | cartoon 2D |
| 6 | AdVenture Capitalist | 2015 | 61,143 | Free | business | humorous | cartoon 2D |
| 7 | Shakes and Fidget | 2016 | 36,990 | Free | fantasy | humorous | cartoon 2D |
| 8 | Forager | 2019 | 35,775 | $19.99 | fantasy | humorous | pixel |
| 9 | IdleOn - The Incremental MMO | 2025 | 30,555 | Free | fantasy | humorous | cartoon 2D |
| 10 | Cell to Singularity | 2021 | 29,120 | Free | cosmic/science | earnest | 3D |
| 11 | Crush Crush | 2016 | 28,756 | Free | fanservice | humorous | anime |
| 12 | Leaf Blower Revolution | 2020 | 26,624 | Free | nature/animals | humorous | pixel |
| 13 | Scritchy Scratchy | 2026 | 22,119 | $6.99 | business | humorous | cartoon 2D |
| 14 | Moon Sweepers | 2026 | 18,942 | $8.99 | sci-fi/space | humorous | 3D |
| 15 | Mr.Mine | 2020 | 18,792 | Free | other | humorous | cartoon 2D |
| 16 | Shelldiver | 2025 | 18,218 | $4.99 | nature/animals | cozy | cartoon 2D |
| 17 | Shop Titans | 2020 | 18,154 | Free | fantasy | humorous | cartoon 2D |
| 18 | Bills Must Be Paid | 2026 | 15,817 | $6.99 | business | humorous | cartoon 2D |
| 19 | Idle Champions of the Forgotten Realms | 2020 | 15,185 | Free | fantasy | earnest | painterly |
| 20 | Melvor Idle | 2021 | 14,866 | $9.99 | fantasy | neutral | minimalist UI |
| 21 | shapez | 2020 | 14,473 | $9.99 | abstract | neutral | minimalist UI |
| 22 | Sakura Clicker | 2015 | 14,283 | Free | fanservice | humorous | anime |
| 23 | Rusty's Retirement | 2024 | 14,013 | $6.99 | nature/animals | cozy | pixel |
| 24 | Nodebuster | 2024 | 14,011 | $2.99 | abstract | neutral | minimalist UI |
| 25 | Revolution Idle | 2025 | 13,349 | Free | abstract | neutral | minimalist UI |
| 26 | NGU IDLE | 2019 | 13,119 | Free | internet meme | humorous | minimalist UI |
| 27 | Angel Legion | 2020 | 11,349 | Free | fanservice | neutral | 3D |
| 28 | Idle Slayer | 2020 | 11,242 | Free | fantasy | humorous | pixel |
| 29 | The Farmer Was Replaced | 2025 | 10,170 | $9.99 | nature/animals | neutral | cartoon 2D |
| 30 | Tap Ninja | 2022 | 10,044 | Free | history/myth | humorous | pixel |

What stands out:
* 18 of the top 30 are humorous, and 19 are free.
* Cartoon 2D art dominates.
* Recent paid breakouts cluster at $5–$10 with a comic premise: Scritchy Scratchy, Bills Must Be Paid, Moon Sweepers.
* Desktop companions (Bongo Cat, TBH: Task Bar Hero, Rusty's Retirement) are a recent breakout format. As a group, though, desktop idlers do not outperform (section 3).

## 2. Themes, tones and opportunity

### The theme × tone grid

![Hit rate by theme and tone](output/figures/theme_tone_hit_rate.png)

* Each cell shows the hit rate after **empirical-Bayes shrinkage**.
* Cells marked * have fewer than 5 labeled games. They are faded and never ranked; 20 of the 68 filled cells fall in this group.
* The full grid is in [output/theme_tone_grid.csv](output/theme_tone_grid.csv). It includes counts, estimated games, median success, 50+ rate, hit rate and the best-reviewed example per cell.

**What shrinkage means in plain words.** A cell with 3 hits out of 5 games has a 60% raw hit rate, which is almost certainly luck.
The method first asks how much hit rates *really* differ between cells, beyond what chance alone would produce.
The answer here is "not much". Theme × tone cells behave as if each one carried an extra ~94 average games' worth of evidence.
Each cell's rate is then pulled toward the 11.7% genre average. Small cells are pulled almost all the way; large cells keep more of their own rate.
The spread of the shrunken grid is only about 8% to 17%. That narrow range is itself a finding: **theme and tone explain little of who becomes a hit.**

### Opportunity score

For each theme, tone, art style and theme × tone cell:

> **opportunity = (shrunken hit rate ÷ genre hit rate) ÷ √(cell's share of releases in the last two years ÷ the median cell's share)**

* Above 1 means the cell performs better than its crowding would suggest.
* A cell twice as crowded as typical needs about 1.4× the hit rate to score the same.
* Crowding is floored at a quarter of the typical cell, so emptiness alone can at most double a score. An empty niche can be empty because nobody wants it.
* The ranking hardly changes when "hit" is replaced with "reached 50 reviews" (Spearman ρ = 0.94).

![Opportunity scatter](output/figures/opportunity_scatter.png)

The upper left of each panel holds cells that perform at or above average while staying uncrowded:

| Level | Highest opportunity | Lowest opportunity |
|---|---|---|
| Theme | horror/occult (hit rate 12.7%, 2.8% of recent releases), cosmic/science (12.0%, 2.4%), food/cooking | nature/animals (11.6%, **20.7%** of releases), fantasy (13.1%, **20.4%**), sci-fi/space |
| Tone | surreal (12.3%, 3.7%), dark (12.8%, 7.3%), earnest | neutral (9.7%, 26.8%), cozy (11.5%, 26.6%), humorous (13.4%, 25.8%) |
| Art | realistic, anime | pixel (11.6%, 26.4%), cartoon 2D (12.6%, 24.9%), 3D |
| Theme × tone (n ≥ 5) | surreal nature/animals (n=8), dark fanservice (n=5), humorous cosmic/science (n=9), humorous horror (n=7), surreal horror (n=5) | **cozy nature/animals** (n=179; 13.7% of recent releases), fantasy neutral, humorous nature/animals, abstract neutral, fanservice neutral |

How to read this:
* **Every top cell is small.** None has a 90% credible interval that clears the genre average.
  The top of the table says "uncrowded and not underperforming", not "proven winner".
* Only two signals are credible at 90% on their own:
  * **Humorous tone beats the average.**
  * **Neutral tone trails it.** So does the neutral-fanservice cell.
* The clearest *saturation* warning is **cozy nature/animals**.
  * It is the single most common combination, at about 1 in 7 recent releases.
  * Its hit rate is exactly average (11.6%).
  * It is cozy farm, pet and garden idlers, the lane Bongo Cat and Rusty's Retirement made famous.
* Fantasy is crowded but keeps a slightly above-average hit rate. Neutral-toned fantasy does not.

## 3. What predicts success: regression

**Model.** Weighted least squares on the age-adjusted success score, with heteroskedasticity-robust (HC1) 95% confidence intervals. n = 1,532.
* **Reference levels:** price under $5, neutral tone, minimalist-UI art, fantasy theme, partial genre fit.
* **Reading the chart:** exp(coefficient) is a multiplier on reviews.
* **Fit:** R² = 0.29.
* **Companion model:** a weighted logistic model for hit (500+). It agrees on every main finding. See [output/regression_coefficients.csv](output/regression_coefficients.csv).

![Regression coefficients](output/figures/regression_forest.png)

| Predictor | Review multiplier (95% CI) | Hit odds ratio (95% CI) | Reading |
|---|---|---|---|
| Free to play (vs <$5) | **9.1× (7.2–11.7)** | **6.4 (4.4–9.3)** | Biggest single factor. It partly reflects that free games collect reviews from far more players, not just more success |
| $5–$9.99 (vs <$5) | **3.9× (2.8–5.4)** | **5.0 (3.3–7.6)** | Cheap paid games do worst. Under $5 looks like a low-confidence signal |
| $10–$19.99 (vs <$5) | **4.4× (2.1–9.2)** | **6.3 (3.0–13.5)** | |
| $20+ | 0.8× (0.1–4.1) | 4.2 (0.7–26) | Too few games to say |
| Core incremental (vs partial) | **1.9× (1.5–2.5)** | **3.1 (2.0–4.6)** | Games built around the loop do better than ones with an idle system attached |
| Has a demo | **1.6× (1.1–2.2)** | **1.6 (1.1–2.5)** | Consistent, moderate |
| Languages (per 2.7× more) | **1.5× (1.4–1.7)** | **1.6 (1.4–1.7)** | Localization goes with success. Successful games also add languages later (reverse causation) |
| Early Access | 1.0× (0.7–1.5) | 1.0 (0.6–1.7) | No detectable effect |
| Text-based / UI-only | 1.6× (0.9–2.8) | **2.1 (1.1–4.2)** | Hit odds credibly higher. Minimal games can succeed |
| Steam item-drop clicker | **0.46× (0.32–0.66)** | **0.18 (0.09–0.38)** | "Games" built to farm trading cards and market items fail |
| Desktop / taskbar idler | 0.9× (0.6–1.3) | 1.1 (0.7–1.9) | The format's breakouts are outliers, not the norm |
| Dark tone (vs neutral) | **1.6× (1.0–2.6)** | **2.0 (1.0–3.9)** | Borderline (p ≈ 0.05) |
| Cozy tone | 1.4× (1.0–2.0) | 1.1 (0.7–1.8) | Borderline on reviews; no effect on hits |
| Humorous tone | 1.2× (0.9–1.6) | 1.4 (0.9–2.1) | Positive but not significant |
| Surreal tone | 1.4× (0.6–2.9) | 2.1 (0.9–5.0) | Positive point estimate; too few games |
| Everyday-life theme (vs fantasy) | **0.54× (0.32–0.93)** | 0.7 (0.3–1.7) | The only theme credibly below fantasy |
| All other themes, all art styles | intervals include 1 | intervals include 1 | No detectable theme or art effect |

**Every non-neutral tone has a positive point estimate relative to neutral.**
The consistent reading: having *a* personality matters more than which one.

**Adding the 15 most common Steam tags** raises R² from 0.29 to 0.35. The positive tags are:
* Pixel Graphics, 1.9×
* Free to Play, 1.8×
* Management, 1.5×
* Casual, Strategy and Simulation, about 1.4× each

**Point & Click** is negative, at 0.6×.

Caveat: tags are applied by players *after* release, and popular games collect more tags. Read these as descriptions of successful games, not as levers.

**Tree-model check.** A gradient-boosted tree model with the same inputs predicts out-of-sample only slightly better than the linear model: 5-fold CV R² of 0.30 vs 0.26.
So there are no large hidden interactions that the linear model misses. Its most important features are:
1. free-to-play
2. languages
3. the $5–$10 price band
4. Pixel Graphics
5. core fit

The theme and tone variables rank low. See [output/tree_importance.csv](output/tree_importance.csv).

## 4. Are humorous and surreal games undersupplied relative to how they perform?

![Tone supply vs hits](output/figures/tone_supply_vs_hits.png)

| Tone | Share of games | Share of releases, last 2 yrs | Hit rate | Hit lift (95% CI) | 50+ lift (95% CI) | Adjusted review multiplier vs neutral (95% CI) |
|---|---|---|---|---|---|---|
| humorous | 28.9% | 25.8% | 14.0% | **1.20 (1.03–1.39)** | 1.10 (0.99–1.22) | 1.24× (0.93–1.64) |
| surreal | 3.7% | 3.7% | 13.3% | 1.14 (0.59–1.88) | 1.04 (0.72–1.54) | 1.35× (0.64–2.86) |
| cozy | 22.4% | 26.6% | 11.3% | 0.97 (0.76–1.18) | 0.99 (0.86–1.13) | 1.42× (1.00–2.02) |
| dark | 4.9% | 7.3% | 14.6% | 1.26 (0.78–1.88) | 1.10 (0.83–1.48) | 1.63× (1.00–2.65) |
| earnest | 8.6% | 9.8% | 12.6% | 1.08 (0.74–1.53) | 1.08 (0.86–1.34) | 1.31× (0.84–2.04) |
| neutral | 31.5% | 26.8% | 8.8% | **0.76 (0.61–0.92)** | **0.87 (0.79–0.97)** | (reference) |

*Lift is the tone's share of hits divided by its share of games; 1 means it wins exactly its fair share. Intervals come from a 1,000-replicate bootstrap that resamples within each sampling stratum.*

**Verdict.**
* **Humor performs, but it is not undersupplied.**
  * Humorous games are the second-most common tone and take about 35% of hits from 29% of games. That raw edge is statistically real.
  * Most of it is a gap with neutral-toned games, which win well under their share.
  * The edge shrinks to a non-significant 1.24× reviews once price, languages, demo and the rest are controlled.
  * Humor's share of releases is also *falling*: from about 37% in 2024 to about 26% in 2026, as cozy releases rose to match it.
  * A fair statement: humor is a sound default that the market has not over-saturated, but there is no hidden shortage of it.
* **Surreal is undersupplied, but its performance is unproven.**
  * Only about 4% of releases are surreal, and that share has stayed between 3% and 4% since 2020.
  * Every surreal estimate points upward: hit lift 1.14, hit odds 2.1× vs neutral.
  * Every interval is wide enough to include "no better than average". With 58 labeled games (15 hits), the data cannot settle it.
* **The independent tag-based check agrees.** It covers all 6,790 tagged games 6+ months old and uses Steam's player tags (Funny, Comedy, Memes, Satire for humor; Surreal, Psychedelic, Abstract, Experimental for surreal) instead of hand labels.
  * Games tagged humorous hit 8.6% vs 7.5% otherwise; the difference has a 95% CI of −0.5 to +2.6 points.
  * Surreal-tagged games hit 9.0% vs 7.7%, with a 95% CI of −0.8 to +3.7 points.
  * Same direction, same lack of certainty.

So the hypothesis as stated, that humorous and surreal games are undersupplied relative to performance, is **not supported for humor**.
For surreal games it is **plausible but unproven**. The stronger, better-supported finding is the mirror image: **tonally blank games underperform.**

## 5. What this means for someone making an incremental game

These are associations, not guarantees (see caveats). In order of evidence strength:

1. **Price and distribution choices matter most.**
   * Free-to-play brings the most reviews.
   * Among paid games, $5–$20 clearly beats under-$5.
   * Ship a demo and localize.
2. **Make the incremental loop the core of the game**, not a side system.
3. **Give it a voice.** Any distinct tone beats none. Humor has the longest track record. Dark and surreal are less crowded, and their numbers point upward but are not yet proven.
4. **Avoid the most crowded lane unless you have a strong hook.**
   * Cozy nature/animal idlers are about 1 in 7 of all recent releases and perform only at average.
   * Fantasy and pixel art are similarly crowded.
5. **Don't build a Steam item-farm clicker.**

## Caveats

* **Survivorship bias.**
  * Games that were removed from Steam are missing. That flatters older years and any category whose failures got delisted.
  * The hit rate by year mixes real decline with the fact that older games had more time to collect reviews.
  * The year-adjusted success score fixes this within years, but not across them.
* **Small samples.**
  * About 30% of theme × tone cells have fewer than 5 labeled games. They are shown but never ranked.
  * Surreal (58 games) and dark (80) are too small to estimate precisely.
  * The empirical-Bayes shrinkage and the wide intervals in this report are there because the small-cell estimates are noisy. Treat every "top opportunity" as a hypothesis.
* **No marketing, streamer or wishlist data.**
  * Many breakouts (Banana, Bongo Cat, Scritchy Scratchy) were driven by streamers, virality or Steam's algorithm. None of that is observable here.
  * Any feature that correlates with marketing effort, such as languages, a demo or a higher price, partly stands in for it.
* **Correlation, not causation.**
  * Successful games add languages and demos, gather more tags and attract more reviews per sale.
  * The regression controls for observed differences only.
  * Free-to-play games collect reviews from non-paying players, so reviews overstate their *revenue* relative to paid games.
* **Reviews are a proxy for sales.** The ratio of sales to reviews varies by price, audience and era.
* **Labels are one person's judgment.**
  * Theme, tone and art were hand-labeled from store pages, screenshots and descriptions, following [docs/codebook.md](docs/codebook.md).
  * There was no second labeler, so tone boundaries (humorous vs surreal, cozy vs neutral) carry some noise. Noise like that tends to *shrink* real differences toward zero.
* **Under-50 games are sampled.** They are a random 1-in-4.9 sample. Rates and shares for them are estimates, and the intervals above account for that.
* **Tags and the tag check.**
  * Steam tags are crowd-sourced and accumulate after release.
  * About 45% of tagged games aren't really incremental games. Only the hand-labeled analysis removes them; the tag-based check does not.
* **2026 is still incomplete.**
  * Games released after mid-June 2026 are excluded from outcome models, though they count toward supply.
  * The 2026 release count already exceeds the totals for 2024 and 2025 combined. Some of the surge may be tag inflation rather than more incremental games.

## Files

| File | Contents |
|---|---|
| [output/top30.csv](output/top30.csv) | Top 30 genre games by reviews |
| [output/theme_tone_grid.csv](output/theme_tone_grid.csv) | Theme × tone: n, estimated games, median success, 50+ and hit rates, best example, small-n flag |
| [output/by_theme.csv](output/by_theme.csv), [by_tone.csv](output/by_tone.csv), [by_art_style.csv](output/by_art_style.csv) | Marginal tables |
| [output/opportunity_theme_tone.csv](output/opportunity_theme_tone.csv) (+ `_theme`, `_tone`, `_art_style`) | Shrunken rates, 90% credible intervals, recent supply, opportunity score |
| [output/regression_coefficients.csv](output/regression_coefficients.csv) | Coefficients for the success model, the success + tags model and the hit logit |
| [output/tree_importance.csv](output/tree_importance.csv) | Gradient-boosting permutation importances |
| [output/tone_supply_vs_performance.csv](output/tone_supply_vs_performance.csv), [tone_share_by_year.csv](output/tone_share_by_year.csv) | Humor/surreal test |
| [output/releases_by_year.csv](output/releases_by_year.csv) | Estimated releases and hit rate by year |
| [output/labeled_games.csv](output/labeled_games.csv) | Every labeled game with labels, outcomes, features and weight |
| [output/results.json](output/results.json) | Every headline number in this report |
