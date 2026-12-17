# Deep dive: 3D incremental games released in 2026

*Same snapshot as [report.md](report.md). Rerun with `python -m steaminc deepdive-3d`.
Outputs are in [output/deepdive_3d/](output/deepdive_3d/). Updated 16 December 2026 after Playrooms was relabeled from "not an incremental" to core (and Potato Please from partial to core).*

## The short version

* **3D is a late-2026 breakout story, not a general advantage.**
  * In the first three quarters of 2026, 3D games did slightly *worse* than other art styles released in the same quarter.
  * In Q4 (October–December) 3D games were about 3× as likely to reach 500 reviews: 7.0% vs 2.3%.
  * **11 of the 15 breakouts released in Q4 are 3D**, even though 3D is only about 20% of Q4 releases.
* **3D raises the ceiling, not the floor.** Across 2026, 3D games are no more likely than others to reach 50 reviews.
  But they are about 1.7× as likely to reach 500 and more than 3× as likely to reach 2,000 as games released in the same month.
* **The winning recipe is narrow.** The 2026 3D hits are almost all:
  * paid, **$5–$10**
  * **humorous or dark** in tone
  * "core" incremental games
  * Sci-fi/space and everyday-life premises are the most common themes.
* **Cheap 3D does not work.** About 57% of 2026 3D games are under $5, and they reach 500 reviews at 1.7%. That is no better than other cheap games.
* **3D supply is rising fast.**
  * 3D was about 9–12% of genre releases in spring.
  * It reached **22–23% in November–December**.
  * Developers are already following the wave, so Q4's advantage may not last.

## Data

* **Games covered:** 1,150 hand-labeled incremental games (core or partial fit) released in 2026. They represent about 3,170 games.
* **3D games:** 186 of those are labeled **3D art**, representing about 520 games.
  * Every 3D game with 50+ reviews is included (100 games).
  * The rest are a random sample of 3D games under 50 reviews, weighted up the same way as in the main report.
* **No new data was collected.** Everything comes from the existing snapshot and labels.

**Why a new method was needed.** The main report only scored games 6+ months old, which drops everything after mid-June 2026, including nearly all of the 3D wave.
Here every game is compared only with **games released in the same month**. A three-week-old game is judged against other three-week-old games, so the review-age problem largely cancels.

## Findings

![3D share and hit rate by quarter](output/deepdive_3d/3d_2026_by_month.png)

### 1. 3D vs other art styles, same release month

**Observed ÷ expected.** This compares the successes 3D games actually got with what they'd get at their own month's non-3D rate. 1.0 means no difference. 95% intervals come from a stratified bootstrap.

| Outcome | 3D obs ÷ expected (95% CI) | Reading |
|---|---|---|
| 50+ reviews | 1.01 (0.78–1.28) | No difference at the low bar |
| 500+ reviews (hit) | 1.67 (0.98–2.48) | Probably better; the interval just touches 1 |
| 2,000+ reviews (breakout) | **3.36 (1.44–6.33)** | Clearly better |

**Regression adjustment.** Release-month fixed effects plus price band, demo, languages, core fit, item-farm flag and tone, with HC1 robust intervals.

| Measure | 3D effect (95% CI) |
|---|---|
| Reviews | **1.36× (1.02–1.83)** |
| Odds of reaching 50 reviews | 1.1 (0.8–1.6), no difference |
| Odds of a hit | **2.0 (1.2–3.4)** |

Without controls the review effect is 1.22× (0.89–1.67). That is because 3D games skew toward the under-$5 band, which drags them down.

### 2. Timing: the effect is concentrated in Q4

| Release quarter | 3D hit rate (hits) | Other hit rate (hits) | 3D breakouts | Other breakouts |
|---|---|---|---|---|
| Q1 | 4.8% (2) | 6.1% (19) | 1 | 7 |
| Q2 | 6.1% (3) | 7.4% (32) | 1 | 7 |
| Q3 | 3.8% (5) | 4.6% (34) | 1 | 9 |
| **Q4** | **7.0% (21)** | **2.3% (27)** | **11** | **4** |

Q1–Q3 differences are within noise. Q4's is not.

**Steam's player-applied "3D" tag tells the same story.** This check covers all 4,358 tagged 2026 games, unsampled and unfiltered.
* Tagged-3D games beat untagged ones on hit rate from June to December. In October it was 9.6% vs 3.0%.
* From February to May they did worse; January was an exception.

### 3. What the successful 2026 3D games share

Every 3D game with 50+ reviews is labeled, so this list is complete. Full list: [output/deepdive_3d/top_3d_2026.csv](output/deepdive_3d/top_3d_2026.csv).

| Game | Released | Reviews | Price | Theme | Tone |
|---|---|---|---|---|---|
| Moon Sweepers | Oct | 18,942 | $8.99 | sci-fi/space | humorous |
| Berry Bury Berry | Jan | 9,921 | $7.99 | nature/animals | surreal |
| SHRED A BILLION | Nov | 6,250 | $6.99 | business/money | humorous |
| SCRAPSCRAP | Dec | 6,022 | $7.99 | sci-fi/space | cozy |
| Can 'Em All | Oct | 5,155 | $6.99 | nature/animals | dark |
| Potato Please | Nov | 5,034 | $9.99 | food | humorous |
| CRACK | Oct | 4,236 | $7.99 | sci-fi/space | humorous |
| Deskrawl: Idle ARPG | Sep | 4,226 | $6.99 | fantasy | dark |
| No Asteroids | Nov | 4,211 | $7.99 | sci-fi/space | humorous |
| Playrooms | Nov | 3,312 | $6.99 | horror/occult | surreal |

**Traits among 2026 3D games.** These are descriptive, and many groups are small. See [within_3d_traits.csv](output/deepdive_3d/within_3d_traits.csv).

| Trait | Group | Labeled games | Hit rate | Hits |
|---|---|---|---|---|
| Price | under $5 | 84 | 1.7% | 5 |
| | **$5–$9.99** | 79 | **12.2%** | **21** |
| | $10–$19.99 | 9 | 9.7% | 2 |
| | free | 13 | 12.2% | 3 |
| Tone | humorous | 66 | 8.8% | 15 |
| | dark | 16 | 12.7% | 5 |
| | cozy | 52 | 3.5% | 5 |
| | neutral | 34 | 2.8% | 3 |
| Theme | **sci-fi/space** | 27 | 11.3% | 7 |
| | fantasy | 22 | 7.7% | 5 |
| | everyday life | 39 | 5.5% | 6 |
| | nature/animals | 31 | 5.4% | 5 |
| Fit | core | 135 | 7.2% | 28 |
| | partial | 51 | 2.3% | 3 |
| Demo | has demo | 75 | 6.3% | 14 |
| | no demo | 111 | 5.7% | 17 |

**Patterns.**
* Within 3D, the $5–$10 band is where the hits are. Under-$5 3D games almost never break through.
* At $5–$10, 3D beats other art styles: 12.2% vs 8.4% hit rate.
* Humorous and dark tones carry most of the hits. Cozy and neutral 3D games rarely hit.
* That tone pattern matches the main report, where a "neutral" tone underperformed. In the 2026 model, humorous, dark and earnest tones all credibly beat neutral on reviews.
* A demo made no visible difference among 3D games, unlike the genre-wide result.

## What this suggests

* There is a live, recent market for **paid ($5–$10), funny or dark, 3D "number-go-up" games**, often with a sci-fi or absurd everyday premise. It produced most of Q4 2026's breakouts.
* **It is a trend, not a law.** Before October, 3D showed no edge at all. 3D's share of releases doubled during 2026.
* If the Q4 hits drew players through streamers or a few viral launches, which this data can't see, later entrants will face a more crowded lane.
* Anyone acting on this should watch whether 2027 Q1 3D releases keep the edge. Rerunning the collection plus `deepdive-3d` in a few months will show it.

## Caveats specific to this deep dive

* **Young games.** Q4 games are 2 to 10 weeks old.
  * Same-month comparison handles most of this, but not all.
  * If 3D games collect reviews faster or slower early on than other games, Q4 ratios could shift as both groups age.
* **Small numbers.**
  * The Q4 result rests on 21 3D hits and 11 breakouts.
  * Several breakouts came within weeks of one another, which suggests a shared cause (a trend or creator coverage) rather than 3D art as such.
* **One snapshot.** There are no review time series, so how fast reviews arrived can't be compared.
* **"3D" is a hand label of the dominant visual style** ([codebook](docs/codebook.md)). The Steam-tag check agrees with the label on about 90% of labeled 2026 games and shows the same pattern.
* All the caveats in [report.md](report.md) apply too: no marketing or streamer data, correlation not causation, and reviews as a proxy for sales.

## Files ([output/deepdive_3d/](output/deepdive_3d/))

| File | Contents |
|---|---|
| `by_month.csv`, `by_quarter.csv` | 3D vs other, per release month and quarter |
| `regressions.csv` | Month fixed-effects models: reviews, 50+ and hit |
| `within_3d_traits.csv` | Rates by price, tone, theme, fit, demo and half-year among 3D games |
| `top_3d_2026.csv` | Top 30 3D games of 2026 |
| `tag_check_by_month.csv` | Same comparison using Steam's 3D tag on all 2026 games |
| `3d_by_year.csv` | 3D share and hit rate, 2020–2026 |
| `results.json` | Headline numbers |
