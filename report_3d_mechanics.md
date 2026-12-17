# Mechanics of 2026's top 3D incremental games, and whether complexity relates to sales

*Follow-up to [report_3d_2026.md](report_3d_2026.md). Same snapshot (15 December 2026). Rerun with `python -m steaminc mechanics`.
Outputs are in [output/deepdive_3d/mechanics/](output/deepdive_3d/mechanics/).
Updated 16 December 2026: Playrooms was relabeled from "not an incremental" to core and now enters the population (#10). The co-op keyword pattern was also fixed: it had matched "scoop", wrongly flagging six games (including Playrooms and One Million Coins) as co-op.*

## What could and could not be measured

| Wanted | Source | Status |
|---|---|---|
| Core loop, tools, automation, skill trees, co-op, end goal | Store page descriptions and feature categories (already cached) | **Yes.** Hand-coded for the top 30. Keyword-flagged for all 186 labeled 2026 3D games |
| How far players get | Steam's global achievement percentages (`GetGlobalAchievementPercentagesForApp`: official, free, no key) | **Yes.** 165 of 186 games have achievements |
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
| 10 | Playrooms | 3,312 / 98% | $6.99 | Pile | Collect 200,000+ balls and return them to ball pits (liminal horror) | Scoop, flashlight, skills, vacuum robots; area keys | Clock out | – | Median achievement 56%; no named ending achievement |
| 11 | Scale the Depths | 2,675 / 90% | $9.99 | Other | Fish, scale, serve mythical customers | Gear upgrades, 4 locations | Lore and secrets; open-ended | – | Collectible achievements under 1% |
| 12 | War of Genesis: Idle Loot | 2,490 / **55%** | Free | Desk-idle | Auto-battling hero on the desktop | Loot, alliances, PvP, Steam Market | Endless | Online | Endless grind |
| 13 | One Million Coins | 2,439 / 92% | $2.49 | Pile | Scoop coins, carry them to deposit | 250+ node skill tree, 7 paths | Exactly 1M coins; **"~2 hours"** | – | 61–71% mastered each skill path |
| 14 | Quadrillion Carrots | 2,106 / 90% | $5.99 | Pile | Pull carrots, carry them to sell point | Pitchfork → vacuum → grenade launcher; helper robots; zones with keys | Clear every field | – | 26% collected every carrot |
| 15 | Selkie's Salvage&Co. | 1,699 / 99% | $7.99 | Pile | Fish ocean garbage and grind it | Tools, relics, shooting | "Clear ocean" | – | 71% cleared the ocean |
| 16 | Scarlet Skips | 1,695 / 81% | $4.99 | Other | One-button jump-rope roguelite | 10 stackable upgrade cards | Score chasing | – | 1 achievement |
| 17 | Lost Bitcoin | 1,658 / 85% | $7.99 | Pile | Dig scrap, burn it, find the right USB stick | 120+ skill-tree upgrades, factory, black holes, Scrap Colossus | Find the stick | 4 | 32% built the Colossus |
| 18 | Rip It! Card Collector | 1,458 / 84% | $6.99 | Other (collection) | Open packs, fill a binder of 1,809 cards | Rip Rig auto-loader, Binder Bot | Complete the binder | – | **68% completed it** |
| 19 | The Last Cat in the Universe | 1,428 / 94% | $6.99 | Other (narrative) | Hover-mine debris to build a home for a cat | "Every upgrade matters"; no prestige | Story ending; **"2–3 hours"** | – | **65% reached the final story beat** |
| 20 | Project P.I.T.T. | 1,414 / 81% | $9.99 | Factory | Make rubber ducks and feed the Maw | Physics production lines: magnets, fans, pistons | Main and secret endings | Online | 5% reached the main ending |
| 21 | Find The Needle | 1,387 / 86% | $14.99 | Pile → factory | Dig a haystack for 24 needles | 5-stage hay industry, excavators, drones, crane | Find all 24 needles | – | ~6% reached the ending; tough |
| 22 | JOHN GLEEP | 1,201 / 98% | $11.99 | Other (roguelite) | Abduct gamblers, run a pachinko casino | Gacha pegs, meta-upgrades | True ending | – | 3% saw the true ending |
| 23 | QuestAway | 1,195 / **48%** | Free | Desk-idle | Party idle RPG by the taskbar | **2,224-node passive tree**, 8 rarities, crafting; paid crystals | Endless | Online | Endless |
| 24 | Unharvest | 1,185 / 75% | $6.99 | Pile (inverse) | Wither fields by touch | Plague upgrades | Story environments | – | ~55% reached the late story beats |
| 25 | Punch The Walls | 947 / 90% | $2.99 | Pile | Punch walls into cubes, vacuum, shred | Fists, explosives; vacuum tiers | Escape the cell | – | 53% finished |
| 26 | Loot Tycoon | 629 / **71%** | $6.99 | Desk-idle style | Auto-combat loot plus shop | Runes, affixes, "thousands of builds" | Endless | – | 30% maxed all levels |
| 27 | Forest Hustle | 621 / 90% | $4.99 | Pile | Chop and mine a forest, pay a 100k debt | Hire dog workers, bases | Pay the debt | – | Unclear (achievements are unnamed) |
| 28 | Carpet Cleaning Simulator | 589 / 85% | $6.99 | Other (**prestige**) | Scrub carpets | Meteor resets time; persistent vs run upgrades | Clear game | – | **66% cleared it** |
| 29 | Spellbound & Shelved | 522 / 89% | Free | Pile (idle) | Gnomes shelve 6,655 books | 200+ upgrades; open/closed sign trade-off | Last book; **"1–3 hours"** | – | 74% bought all upgrades |
| 30 | We March as One | 508 / 94% | $9.99 | Other (auto-battler) | Paint an army, fight | Branching skill tree, 5 modes | Campaign levels | – | 25% beat level 50 |

### What the winners have in common

* **One dominant recipe.** 16 of the 30 are "pile" games, including 6 of the top 9 and every co-op game in the top 10. The structure is the same every time:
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
* **Prestige resets are almost absent.** Only Carpet Cleaning Simulator, at #28, is built on a reset loop. The Last Cat in the Universe advertises *not* having one.
* **The most system-heavy winners are the worst-rated.**
  * The four desktop and loot idle RPGs have the deepest systems: a 2,224-node tree, eight rarities, Steam Market trading, paid crystals.
  * They score **48–71% positive**, against roughly 90% for pile games.
  * They still reach 600–4,200 reviews, mostly through free-to-play or Steam Market audiences.

## Does complexity, or sloppy upgrades, go with sales?

This comparison uses all 186 labeled 2026 3D games: the 31 with 500+ reviews (the top 30 above plus Farm to Fortune at 503), 69 with 50–499 reviews and 86 under 50 (weighted). Each feature is tested on its own, controlling for release month and price band. A joint model then adds them together.

![Mechanics vs reviews](output/deepdive_3d/mechanics/mechanics_vs_reviews.png)

| Feature (from store pages) | Share, 500+ group | Share, 50–499 group | Share, under 50 | Reviews multiplier when present (95% CI) |
|---|---|---|---|---|
| Number of advertised systems (0–10) | median 3 | median 3 | median 3 | 1.16× per system (0.97–1.39), **no relationship** |
| Skill tree | 19% | 17% | 23% | 0.90× (0.45–1.78), none |
| Automation | 45% | 42% | 41% | 0.98× (0.54–1.76), none |
| Collectibles / secrets | 23% | 33% | 19% | 1.07× (0.53–2.17), none |
| Defined ending | 19% | 22% | 23% | 1.35× (0.69–2.64), none |
| Prestige / reset | 6% | 7% | 15% | 0.57× (0.28–1.15), *leans negative* |
| Finite target to clear (rough keyword flag) | 58% | 45% | 33% | **2.1× (1.2–3.8)**; 1.4× (0.8–2.5) after the polish controls |
| Tool ladder (tools named) | 68% | 52% | 36% | **2.5× (1.4–4.4)** |
| Online co-op | 29% | 26% | 8% | **5.0× (2.1–12.0)**; **2.5× (1.0–6.1)** jointly |
| Controller support | 68% | 38% | 22% | **5.3× (2.6–10.7)**; 4.2× jointly |
| Achievements (per 2.7× more) | median 32 | 22 | 19 | **1.4× (1.2–1.7)** |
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
3. **The other signal is a premise you can explain in one line**: a finite pile to clear. It is strong on its own, but overlaps with polish, so the joint model can't separate them. Hand codes for all 186 games ([below](#do-features-work-better-in-combination)) show the pile is the part that matters; the escalating tool adds nothing once the pile is known.
4. **Sloppy upgrades can't be tested directly without review text.** Two indirect signals:
   * Across the 100 games with 50+ reviews, the number of advertised systems has essentially no correlation with % positive (Spearman ρ = 0.03).
   * The high-rated winners still include filler. SHRED A BILLION, for example, has several minor or redundant proficiency upgrades (from hands-on play) and is still 96% positive. That suggests players forgive filler upgrades when the core physical loop feels good and the game is short enough to finish.
   * Where players *do* punish design, it's the endless, monetized desktop loot RPGs (48–71% positive), which is the opposite of minimal.

### Do features work better in combination?

Three combinations were chosen in advance from the findings above. This is not a search over every pair, which with about 190 pairs would turn up around 10 "significant" pairs by chance alone. Each pair is tested as an interaction in the same month- and price-adjusted model. The **interaction** is how much more (above 1) or less (below 1) the pair gives than its two separate effects combined; 1.0 means they simply stack.

**Hand codes for all 186 games.** The keyword flags miss too much for this, so the four features were hand-coded for every game from its store text (`labels/mechanics_3d_combo_handcodes.csv`).
- **Blind:** games were read in shuffled order, with names and review counts removed.
- **Rules:**
  - **Finite target:** a countable stock or area the game is about clearing or filling (a pile, a field, a jar).
  - **Tool ladder:** named tools that replace each other ("hands → bucket → shovel → vacuum"). A bare "upgrade your tools" doesn't count.
  - **Automation:** helpers or machines that do the main work.
  - **Co-op:** as Steam lists it.
- **Agreement with the keyword flags:** finite target 72%, tool ladder 69%, automation 77%, co-op 100%.
  - The hand codes catch pile games the keywords missed: CRACK, No Asteroids, Playrooms, Unharvest.
  - They drop keyword false positives: Deskrawl, Scarlet Skips.
  - The tool-ladder rule is deliberately stricter than the earlier store-only coding in [report_3d_game_loops.md](report_3d_game_loops.md), which counted CRACK, Scale the Depths and similar games on a generic "better tools". The keyword column below is close to that lenient reading.

**Each feature alone (hand codes):**

| Feature | Share of games (weighted) | Reviews multiplier (95% CI) | Keyword-flag version |
|---|---|---|---|
| Finite target | 25% | **3.0× (1.4–6.3)** | 2.1× (1.2–3.8) |
| Tool ladder (strict) | 22% | 1.9× (0.97–3.9), p = 0.06 | 2.5× (1.4–4.4) |
| Automation | 58% | 1.1× (0.6–2.0) | 0.98× |
| Co-op | 12% | **5.0× (2.1–12.0)** | 5.0× (2.1–12.0) |

**Combinations (hand codes):**

| Combination | Interaction (95% CI) | Both vs neither | Share reaching 500+ reviews (weighted) |
|---|---|---|---|
| Finite target × tool ladder | 0.31 (0.07–1.41), p = 0.13 | 2.7× (1.1–6.4) | neither 3.9% (115 games) · ladder only **0%** (10) · target only 16.2% (26) · both 11.0% (35) |
| Co-op × finite target | 0.69 (0.12–3.9), p = 0.68 | 7.3× (2.2–24.1) | solo, no target 3.0% (112) · solo with target 12.1% (40) · co-op, no target 14.4% (13) · co-op with target 14.8% (21) |
| Automation × finite target | 0.63 (0.17–2.4), p = 0.50 | 2.9× (1.1–7.7) | neither 4.1% (52) · target only 11.5% (25) · automation only 3.2% (73) · both 13.9% (36) |

The same three tests on the rough keyword flags are kept in `combo_models.csv` and `combo_cells.csv` for comparison.

**What this shows:**

1. **The finite target is what matters; the tool ladder rides along with it.**
   - With better codes, the finite target alone is the strongest design signal: 3.0× the reviews.
   - Most strict tool ladders (35 of 45) appear in finite-target games.
   - The 10 games with a tool ladder but no finite target include no game with 500+ reviews.
   - Adding a tool ladder to a finite target doesn't raise the hit rate (16% without, 11% with). The interaction leans negative but is within noise.
   - So the "finite pile plus tool ladder" recipe is really "finite pile". The tool ladder is how those games show progress, not a separate driver.
2. **Co-op helps on its own, with or without a pile.**
   - The keyword version suggested co-op worked mainly *outside* pile games. That came from the flag missing CRACK and No Asteroids; with hand codes the interaction is close to 1 (0.69, very wide interval).
   - Co-op games reach 500 reviews at about 14–15% either way, against 3% for solo games without a target.
3. **Automation adds nothing, with or without a pile.**
   - The keyword hint that automation helps in pile games doesn't survive. Among finite-target games, the 500+ rate is about the same with automation (13.9%) as without (11.5%).

**Takeaway.** Combinations add nothing beyond the single features. Among design features, two separate the games that get noticed: a finite thing to clear or fill, and co-op. The two simply stack (co-op games with a target: 7.3× vs solo games with neither). Tool ladders and automation are common in the winners, but they don't predict success once the target is known.

Both shrink once polish is in the model. In the joint model with controller support and the other features (`joint_model_hand.csv`):
- Finite target: 1.8× (0.86–3.8).
- Co-op: 2.4× (0.93–6.1), p = 0.07.
- Controller support stays at 4.2×.

So they are real differences between games, but part of what they pick up is that the more finished, better-supported games also tend to have them.

**Limits.**
- The codes come from one reader of store text, not from play.
- With 31 games at 500+ reviews, an interaction would need to be large to show up. "No interaction found" means none big enough to detect, not none at all.
- Co-op and a finite target could also be signs of a better-funded or better-marketed game rather than causes.

**In short:** among 2026's 3D incrementals, success goes with a crisp premise, a satisfying physical loop, a tool ladder, co-op and polish. Neither the depth nor the tidiness of the upgrade tree shows a measurable relationship with sales.

## Caveats

* **Store text is marketing.** Features are what developers chose to mention. A game can have a skill tree it doesn't advertise.
  * The keyword flags for all 186 games are rough. They catch only about two-thirds (11 of 16) of the top 30's pile games against the hand codes.
  * The hand codes cover only the top 30.
* **Achievement percentages** count players who launched the game, not owners.
  * Unlocker tools and hidden joke achievements distort the rarest-achievement figures.
  * Games released in December have had little time for players to finish.
  * "Completion" was read from achievement names by hand and is approximate.
* **No playtime or review text.** Hours to complete and upgrade-quality complaints remain unmeasured.
  * If Steam's review endpoint comes back, reviewer playtime and keyword counts ("pointless upgrades", "too short", "grind") would answer both questions directly.
  * HowLongToBeat would also help, but scraping it is against its terms. Entering a few values by hand would work.
* **Small numbers and young games.** There are 31 games with 500+ reviews, and most launched in the last ten weeks. All of the caveats in the earlier two reports apply.

## Files ([output/deepdive_3d/mechanics/](output/deepdive_3d/mechanics/))

| File | Contents |
|---|---|
| `games_3d_2026_mechanics.csv` | All 186 games: outcomes, keyword mechanic flags, stated upgrade counts and hours, store features, achievement stats |
| `feature_by_group.csv` | Feature prevalence and medians by review group (weighted) |
| `feature_effects.csv` | Month- and price-adjusted review multiplier for each feature |
| `joint_model.csv` | The "jointly" column above: co-op, controller, system count, prestige, skill tree, automation and finite target in one model |
| `combo_models_hand.csv`, `combo_cells_hand.csv`, `hand_single_effects.csv`, `joint_model_hand.csv` | The combination tests, single effects and joint model on the hand codes for all 186 games |
| `combo_models.csv`, `combo_cells.csv` | The same combination tests on the keyword flags, for comparison |
| `rating_vs_systems.json` | Spearman ρ between advertised systems and % positive, games with 50+ reviews |
| `mechanics_vs_reviews.png` | Chart above |

Achievement responses are cached in `data/raw/achievements/`.
