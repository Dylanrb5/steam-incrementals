# Mechanics of 2026's top 3D incremental games, and whether complexity relates to sales

*Follow-up to [report_3d_2026.md](report_3d_2026.md). Same snapshot (15 December 2026). Rerun with `python -m steaminc mechanics`.
Outputs are in [output/deepdive_3d/mechanics/](output/deepdive_3d/mechanics/).*

## What could and could not be measured

| Wanted | Source | Status |
|---|---|---|
| Core loop, tools, automation, skill trees, co-op, end goal | Store page descriptions and feature categories (already cached) | **Yes.** Hand-coded for the top 30. Keyword-flagged for all 185 labeled 2026 3D games |
| How far players get | Steam's global achievement percentages (`GetGlobalAchievementPercentagesForApp`: official, free, no key) | **Yes.** 164 of 185 games have achievements |
| Hours to complete casually | Reviewer playtime from Steam reviews | **No.** The review endpoint still redirects to the store homepage, as it has since 14 December. Only lengths the developers state themselves are available |
| Redundant or sloppy upgrades | Review text | **No**, for the same reason. Store pages describe upgrades but not their quality. Percent positive is the only quality signal |

Most games were not played for this analysis. "Mechanics" here means what each developer advertises. Store pages don't show finer details, such as redundant upgrades or how much running back and forth a loop involves.

## The top 30, hand-coded

**Archetypes:**
* **Pile:** a finite mountain of stuff to clear, hauled to a sink.
* **Factory:** production lines feeding a sink.
* **Desk-idle:** an idle RPG that runs on the desktop.
* **Other:** hybrids.

**Completion signal:** the share of players with the game's ending or completion achievement, where its name makes that identifiable.

| # | Game | Reviews / % pos | Price | Archetype | Core loop | Escalation and automation | End state | Co-op | Completion signal |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Moon Sweepers | 18,942 / 82% | $8.99 | Pile | Brush lunar dust, fill storage, deliver to depots | Toothbrush → better tools, more capacity, vehicles, placeable depots | Clean the whole Moon | **16** | 8% cleaned 100% of the Moon; long tail |
| 2 | Berry Bury Berry | 9,921 / 98% | $7.99 | Factory + explore | Grow berries with "Berry Buddies", sell, bury in the Hole | Upgrade tree, gadgets, higher berry tiers | **Multiple endings**, secrets | – | 26% got 100%; 32% bought all upgrades |
| 3 | SHRED A BILLION | 6,250 / 96% | $6.99 | Pile | Carry bills to the shredder | Hands → bucket → shovel → vacuum; 100+ upgrades, skill tree, relics, 16 drones | Exactly 1B bills, 5 levels, golden key, door | 4 | **44% got every achievement** |
| 4 | SCRAPSCRAP | 6,022 / 97% | $7.99 | Pile | Smash physics junk, press it into blocks, stack a tower | 100+ upgrades, magnet, robot workers | Finish the tower | 3 | **82% finished the game** |
| 5 | Can 'Em All | 5,155 / 97% | $6.99 | Factory | Kill creatures, crush them, can them, sell (dark comedy) | Weapons, vacuum, machines, conveyors, full automation | Endings ("FreedomAtLast") | – | 54–81% reached the endings |
| 6 | Potato Please | 5,034 / 91% | $9.99 | Pile | Peel potatoes by hand, toss them in water (Soviet satire) | Bulk collection, then machines, then automation | Finish the pile | – | Rarest achievements ~0%: hidden gags |
| 7 | CRACK | 4,236 / 93% | $7.99 | Pile (single target) | Crack a giant egg | Tool upgrades, hidden rooms | "Find out what's inside" | 4 | Median achievement only 12%: long or obscure |
| 8 | Deskrawl: Idle ARPG | 4,226 / **55%** | $6.99 | Desk-idle | Hero farms loot at the bottom of the screen | Heroes, minions, town, Steam Market trading | Endless | – | n/a (endless) |
| 9 | No Asteroids | 4,211 / 94% | $7.99 | Pile | Dig a 5M m³ asteroid against a 90-day clock | Pickaxe → missile swarm; ship guns auto-fire | Asteroid gone or impact ending | **8** | 7.6% saw the impact ending |
| 10 | Scale the Depths | 2,675 / 90% | $9.99 | Other | Fish, scale, serve mythical customers | Gear upgrades, 4 locations | Lore and secrets; open-ended | – | Collectible achievements under 1% |
| 11 | War of Genesis: Idle Loot | 2,490 / **55%** | Free | Desk-idle | Auto-battling hero on the desktop | Loot, alliances, PvP, Steam Market | Endless | Online | Endless grind |
| 12 | One Million Coins | 2,439 / 92% | $2.49 | Pile | Scoop coins, carry them to deposit | 250+ node skill tree, 7 paths | Exactly 1M coins; **"~2 hours"** | – | 61–71% mastered each skill path |
| 13 | Quadrillion Carrots | 2,106 / 90% | $5.99 | Pile | Pull carrots, carry them to sell point | Pitchfork → vacuum → grenade launcher; helper robots; zones with keys | Clear every field | – | 26% collected every carrot |
| 14 | Selkie's Salvage&Co. | 1,699 / 99% | $7.99 | Pile | Fish ocean garbage and grind it | Tools, relics, shooting | "Clear ocean" | – | 71% cleared the ocean |
| 15 | Scarlet Skips | 1,695 / 81% | $4.99 | Other | One-button jump-rope roguelite | 10 stackable upgrade cards | Score chasing | – | 1 achievement |
| 16 | Lost Bitcoin | 1,658 / 85% | $7.99 | Pile | Dig scrap, burn it, find the right USB stick | 120+ skill-tree upgrades, factory, black holes, Scrap Colossus | Find the stick | 4 | 32% built the Colossus |
| 17 | Rip It! Card Collector | 1,458 / 84% | $6.99 | Other (collection) | Open packs, fill a binder of 1,809 cards | Rip Rig auto-loader, Binder Bot | Complete the binder | – | **68% completed it** |
| 18 | The Last Cat in the Universe | 1,428 / 94% | $6.99 | Other (narrative) | Hover-mine debris to build a home for a cat | "Every upgrade matters"; no prestige | Story ending; **"2–3 hours"** | – | **65% reached the final story beat** |
| 19 | Project P.I.T.T. | 1,414 / 81% | $9.99 | Factory | Make rubber ducks and feed the Maw | Physics production lines: magnets, fans, pistons | Main and secret endings | Online | 5% reached the main ending |
| 20 | Find The Needle | 1,387 / 86% | $14.99 | Pile → factory | Dig a haystack for 24 needles | 5-stage hay industry, excavators, drones, crane | Find all 24 needles | – | ~6% reached the ending; tough |
| 21 | JOHN GLEEP | 1,201 / 98% | $11.99 | Other (roguelite) | Abduct gamblers, run a pachinko casino | Gacha pegs, meta-upgrades | True ending | – | 3% saw the true ending |
| 22 | QuestAway | 1,195 / **48%** | Free | Desk-idle | Party idle RPG by the taskbar | **2,224-node passive tree**, 8 rarities, crafting; paid crystals | Endless | Online | Endless |
| 23 | Unharvest | 1,185 / 75% | $6.99 | Pile (inverse) | Wither fields by touch | Plague upgrades | Story environments | – | ~55% reached the late story beats |
| 24 | Punch The Walls | 947 / 90% | $2.99 | Pile | Punch walls into cubes, vacuum, shred | Fists, explosives; vacuum tiers | Escape the cell | – | 53% finished |
| 25 | Loot Tycoon | 629 / **71%** | $6.99 | Desk-idle style | Auto-combat loot plus shop | Runes, affixes, "thousands of builds" | Endless | – | 30% maxed all levels |
| 26 | Forest Hustle | 621 / 90% | $4.99 | Pile | Chop and mine a forest, pay a 100k debt | Hire dog workers, bases | Pay the debt | – | Unclear (achievements are unnamed) |
| 27 | Carpet Cleaning Simulator | 589 / 85% | $6.99 | Other (**prestige**) | Scrub carpets | Meteor resets time; persistent vs run upgrades | Clear game | – | **66% cleared it** |
| 28 | Spellbound & Shelved | 522 / 89% | Free | Pile (idle) | Gnomes shelve 6,655 books | 200+ upgrades; open/closed sign trade-off | Last book; **"1–3 hours"** | – | 74% bought all upgrades |
| 29 | We March as One | 508 / 94% | $9.99 | Other (auto-battler) | Paint an army, fight | Branching skill tree, 5 modes | Campaign levels | – | 25% beat level 50 |
| 30 | Farm to Fortune | 503 / 95% | $2.99 | Other (farm idle) | Grow and sell crops | Tools, land expansion | Open-ended | – | 11% sold 100k |

### What the winners have in common

* **One dominant recipe.** 15 of the 30 are "pile" games, including 6 of the top 9 and every co-op game in the top 10. The structure is the same every time:
  * A **single absurd, finite target**: a billion bills, a Moon of dust, an asteroid, a haystack, a million coins.
  * A **physical first-person loop**: pick up, carry, deposit.
  * A **tool ladder** from bare hands to something ridiculous: vacuum, grenade launcher, black hole, missile swarm.
  * **Late automation**: drones, robots, auto-firing guns.
  * A visible **countdown** to the end.
* **The upgrade system is rarely the selling point.** Only 5 of the 30 state an upgrade count:
  * SHRED A BILLION: 100+
  * SCRAPSCRAP: 100+
  * Lost Bitcoin: 120+
  * Spellbound & Shelved: 200+
  * One Million Coins: a 250+ node tree
  
  The pitch is the premise and the tool ladder, not the tree. Skill trees appear in only 6 of the 30.
* **Online play is common at the top.** 8 of the top 22 have online co-op or multiplayer, and Moon Sweepers (16 players) and No Asteroids (8 players) lean on it. Co-op is also what makes these games easy for groups of streamers to play together.
* **Humor through premise.** Deadpan bureaucracy (Moon Sweepers, No Asteroids, Potato Please), dark absurdity (Can 'Em All) or pure nonsense (Berry Bury Berry, CRACK). Almost none are tonally neutral.
* **Short and finishable is normal, and stated openly.**
  * Developers state lengths of 1–3 hours (One Million Coins, The Last Cat in the Universe, Spellbound & Shelved).
  * Many winners show **50–80% of players reaching the end**: SCRAPSCRAP, Can 'Em All, The Last Cat in the Universe, Rip It!, Carpet Cleaning, Selkie's, Punch The Walls.
  * That is unusually high for Steam, and fits a game designed to be finished in an evening or two.
  * The exceptions are longer co-op games where few players reach the end: Moon Sweepers (8%), No Asteroids (8%), Project P.I.T.T. (5%).
* **Prestige resets are almost absent.** Only Carpet Cleaning Simulator, at #27, is built on a reset loop. The Last Cat in the Universe advertises *not* having one.
* **The most system-heavy winners are the worst-rated.**
  * The four desktop and loot idle RPGs have the deepest systems: a 2,224-node tree, eight rarities, Steam Market trading, paid crystals.
  * They score **48–71% positive**, against roughly 90% for pile games.
  * They still reach 600–4,200 reviews, mostly through free-to-play or Steam Market audiences.

## Does complexity, or sloppy upgrades, go with sales?

This comparison uses all 185 labeled 2026 3D games: the top 30 (500+ reviews), 69 with 50–499 reviews and 86 under 50 (weighted). Each feature is tested on its own, controlling for release month and price band. A joint model then adds them together.

![Mechanics vs reviews](output/deepdive_3d/mechanics/mechanics_vs_reviews.png)

| Feature (from store pages) | Share, 500+ group | Share, 50–499 group | Share, under 50 | Reviews multiplier when present (95% CI) |
|---|---|---|---|---|
| Number of advertised systems (0–10) | median 3 | median 3 | median 3 | 1.16× per system (0.96–1.39), **no relationship** |
| Skill tree | 20% | 17% | 23% | 0.91× (0.46–1.81), none |
| Automation | 47% | 42% | 41% | 0.99× (0.55–1.78), none |
| Collectibles / secrets | 23% | 33% | 19% | 1.09× (0.54–2.21), none |
| Defined ending | 20% | 22% | 23% | 1.38× (0.71–2.69), none |
| Prestige / reset | 7% | 7% | 15% | 0.58× (0.29–1.16), *leans negative* |
| Finite target to clear (rough keyword flag) | 60% | 45% | 33% | **2.1× (1.2–3.8)**; 1.4× (0.8–2.6) after the polish controls |
| Tool ladder (tools named) | 67% | 52% | 36% | **2.5× (1.4–4.2)** |
| Online co-op | 33% | 26% | 12% | **3.4× (1.5–7.7)**; 1.9× (0.9–4.2) jointly |
| Controller support | 67% | 38% | 22% | **5.2× (2.6–10.3)**; 4.3× jointly |
| Achievements (per 2.7× more) | median 30 | 22 | 19 | **1.4× (1.2–1.7)** |
| Median % positive | 90% | 80% | 88% (n = 71 with a score) | |

**The answer:**

1. **Complexity, measured as the number of advertised systems, has no detectable relationship with sales.**
   * The same is true of skill trees, automation, collectibles and endings taken separately.
   * Winners and also-rans advertise the same median of three systems.
   * Prestige leans *negative*, but not significantly.
   * Stated upgrade counts look positive, but only 22 games state one. That is too few to rely on.
2. **What does go with sales is polish and reach, not depth.**
   * Controller support, online co-op, more achievements and Steam Cloud all line up with more reviews.
   * Read these as signs of a finished, well-supported product rather than causes. Successful games also add controller support and achievements after launch, so some of the arrow runs backwards.
3. **The other signal is a premise you can explain in one line**: a finite pile plus an escalating tool. It is strong on its own, but overlaps with polish, so the joint model can't separate them.
4. **Sloppy upgrades can't be tested directly without review text.** Two indirect signals:
   * Across the 99 games with 50+ reviews, the number of advertised systems has essentially no correlation with % positive (Spearman ρ = 0.06).
   * The high-rated winners still include filler. SHRED A BILLION, for example, has several minor or redundant proficiency upgrades (from hands-on play) and is still 96% positive. That suggests players forgive filler upgrades when the core physical loop feels good and the game is short enough to finish.
   * Where players *do* punish design, it's the endless, monetized desktop loot RPGs (48–71% positive), which is the opposite of minimal.

**In short:** among 2026's 3D incrementals, success goes with a crisp premise, a satisfying physical loop, a tool ladder, co-op and polish. Neither the depth nor the tidiness of the upgrade tree shows a measurable relationship with sales.

## Caveats

* **Store text is marketing.** Features are what developers chose to mention. A game can have a skill tree it doesn't advertise.
  * The keyword flags for all 185 games are rough. They catch only about two-thirds (10 of 15) of the top 30's pile games against the hand codes.
  * The hand codes cover only the top 30.
* **Achievement percentages** count players who launched the game, not owners.
  * Unlocker tools and hidden joke achievements distort the rarest-achievement figures.
  * Games released in December have had little time for players to finish.
  * "Completion" was read from achievement names by hand and is approximate.
* **No playtime or review text.** Hours to complete and upgrade-quality complaints remain unmeasured.
  * If Steam's review endpoint comes back, reviewer playtime and keyword counts ("pointless upgrades", "too short", "grind") would answer both questions directly.
  * HowLongToBeat would also help, but scraping it is against its terms. Entering a few values by hand would work.
* **Small numbers and young games.** There are 30 winners, and most launched in the last ten weeks. All of the caveats in the earlier two reports apply.

## Files ([output/deepdive_3d/mechanics/](output/deepdive_3d/mechanics/))

| File | Contents |
|---|---|
| `games_3d_2026_mechanics.csv` | All 185 games: outcomes, keyword mechanic flags, stated upgrade counts and hours, store features, achievement stats |
| `feature_by_group.csv` | Feature prevalence and medians by review group (weighted) |
| `feature_effects.csv` | Month- and price-adjusted review multiplier for each feature |
| `mechanics_vs_reviews.png` | Chart above |

Achievement responses are cached in `data/raw/achievements/`.
