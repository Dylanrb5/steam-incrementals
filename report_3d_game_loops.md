# Game loops of 14 popular 3D incrementals

*Companion to [report_3d_mechanics.md](report_3d_mechanics.md). That report read store pages for every 2026 3D incremental. This one goes deep on 14 games, using fan wikis, guides and reviews, and maps their loops onto one shared vocabulary. 

## What this covers and how to read it

**The 14 games.**

  - SCRAPSCRAP
  - Playrooms
  - SHRED A BILLION
  - Can 'Em All
  - Quadrillion Carrots
  - One Million Coins
  - Berry Bury Berry
  - Moon Sweepers
  - Potato Please
  - CRACK
  - No Asteroids
  - Scale the Depths
  - Selkie's Salvage&Co.
  - Lost Bitcoin

**Sources.**
- Most detail comes from launch-window fan guides and wikis, chiefly whisperofthehouse.com, gamerblurb.com, grindnstrat.com, treyexgaming.com, keengamer.com, prodigygamers.com and berryburyberrywiki.com.
- Steam store text and a few reviews fill gaps. The full source list is at the end.
- Guides from a game's first week can be wrong or out of date after patches.
- Where guides disagreed (prices, names, prerequisites), the text below says so or uses the most widely agreed version.

**Coverage is uneven.**
- Lost Bitcoin, No Asteroids, Moon Sweepers, Quadrillion Carrots and Can 'Em All have full upgrade lists online.
- SHRED A BILLION, SCRAPSCRAP, One Million Coins and Berry Bury Berry are only partly documented.
- Selkie's Salvage&Co. has no guides at all, only its store page and two short reviews.
- "Not found" in the matrices means the sources didn't mention it, not that the game lacks it.

**Comparison set.** Section 5 adds 20 low-review games of the same format, drawn at random, and compares them with the 14 hits.

**Playrooms.**
- Playrooms was first labeled "not an incremental" in this project's dataset, as liminal horror, so it was missing from the earlier 3D reports.
- The research here shows a standard incremental loop: collect, deposit, earn money, buy skills, tools and vacuum robots. It has since been relabeled as core and the 3D reports rerun (16 December 2026). Potato Please was moved from partial to core also.

---

## 1. A shared vocabulary

Every one of these games uses the same backbone under different names.

1. **Pile:** a source of raw items.
2. **Carry:** the player moves a limited load.
3. **Sink:** a station pays out.
4. **Spend:** upgrades.
5. **Hand off:** each step gets handed to automation, one at a time.

The concepts below name the parts so they can be compared across games. Each row gives the abstract term, what it means, and what each game calls it.

### Where the stuff comes from

| Concept | Meaning | What the games call it |
|---|---|---|
| **Finite pile** | A fixed, countable stock that you empty. Emptying it is the goal. | SHRED (1,000,000,000 bills), One Million Coins (1,000,000 coins), Playrooms (200,000+ balls), No Asteroids (5,000,000 m³), Potato Please (60,000-potato quota), Quadrillion Carrots (fields with set carrot counts), Moon Sweepers (163,830 hexes), Lost Bitcoin (the heap), CRACK (the egg) |
| **Renewable source** | Input keeps arriving, so the goal is the rate, not emptying it. | Can 'Em All (truck deliveries of creatures), Berry Bury Berry (Berry Buddies grow berries), Scale the Depths (fish) |
| **Terrain harvest** | The world surface itself is the pile: you dig or clean it rather than pick up objects. | Moon Sweepers (dust on hexes), No Asteroids (rock volume), CRACK (egg shell layers) |
| **Countdown counter** | A big on-screen number of what's left. | SHRED, One Million Coins, No Asteroids (m³ left), Potato Please (60,000/60,000), Moon Sweepers (% of Moon), Lost Bitcoin (scrap remaining), Playrooms (pit counters), Quadrillion Carrots (field counters) |

### Getting paid: sinks and conversion

| Concept | Meaning | What the games call it |
|---|---|---|
| **Sink** | The station that turns items into currency. Every game has exactly one main sink. | Shredder (SHRED), furnace (Lost Bitcoin), the Hole (Berry Bury Berry), Depot (Moon Sweepers), Trade Terminal (No Asteroids), deposit station (One Million Coins), sales pipes (Quadrillion Carrots), chute (Potato Please), ball pits (Playrooms), seller tube (Can 'Em All), Resource Depot (CRACK), customers (Scale the Depths), Power Press / Trash Tower (SCRAPSCRAP) |
| **Converter** | An intermediate station that changes the item's form before the sink. | Scrap Press (scrap → trash cube, SCRAPSCRAP), Grinder (body → cans, Can 'Em All), peeling station or drums (Potato Please), scaling station (Scale the Depths), grinder (Selkie's), Packager (dust → capsules, Moon Sweepers), Collector boxes (Quadrillion Carrots) |
| **Multi-step chain** | The raw item passes through one or more converters before it pays. | SCRAPSCRAP: junk → scrap → press → cube → Power Press. Can 'Em All: creature → body → grinder → can → tube. Quadrillion Carrots: planted → pulled → loose → boxed → hauled → sold. Potato Please: pile → sack → peel → chute |
| **Value-add path** | An optional branch or upgrade line that raises value per unit. | Moon Sweepers (Pressure Chamber: dust → Moon Sand at 3× value; Stone Press → Moonstone at 7×), Lost Bitcoin (factory goods, Furnace efficiency up to ×3.25), Can 'Em All (Premium, Shiny and Smoked cans), No Asteroids (Refining), Quadrillion Carrots (Carrot Price), SHRED (deeper bills are worth more) |

### The player's hands

| Concept | Meaning | What the games call it |
|---|---|---|
| **Carry limit and trips** | The player can only move so much before returning to the sink. This is the central friction in all 14 games. | Bag (SHRED, Playrooms), inventory (Quadrillion Carrots, starting at 5), tank (Lost Bitcoin vacuum), bucket (CRACK, Scale the Depths), container (Moon Sweepers brushes), Cargo Hold (No Asteroids) |
| **Tool ladder** | A sequence of tools, each replacing the last with more area or power. | SHRED: hands → bucket → shovel → vacuum. Moon Sweepers: toothbrush → nail brush → hand brush → brooms. Quadrillion Carrots: hands → pitchfork → rake → vacuum → grenade launcher → air strike → boomerang. No Asteroids: pickaxe → sledgehammer → drill → laser → plasma cutter → missile swarm → lance and slicer |
| **Active ability** | A burst move on a cooldown, usually area-of-effect. | Energy Blast, Ground Pound and Black Hole (SCRAPSCRAP); ARMFUL, HEAVE, GROUND POUND, OVERLOAD and RALLY (SHRED); Hand ability (One Million Coins); Harvest Wave and Carrot Stream (Quadrillion Carrots); Shockwave (Can 'Em All); Charges (No Asteroids); Black hole shot and X-ray pulse (Lost Bitcoin) |

### Automation

| Concept | Meaning | What the games call it |
|---|---|---|
| **Worker (bot)** | A mobile unit that does one of the player's jobs. | Helper bots (SCRAPSCRAP), drones (SHRED, Lost Bitcoin, No Asteroids), robots (Quadrillion Carrots), Vacuum Robots (Playrooms), Robot Vacuums and J.O.O.N.A.S. (Moon Sweepers), Workbots (CRACK), Corpse Roomba (Can 'Em All) |
| **Specialized roles** | Different worker types each own one step of the pipeline, mirroring the chain. | SCRAPSCRAP: Puncher / Compact / Scrap Transport / Power Hauler. Quadrillion Carrots: Plucker / Collector / Hauler. Lost Bitcoin: Collector drones / Scrap miners / repair robot for finds. No Asteroids: Digger / Prospector / Oxygen / Sapper |
| **Producer** | A unit that creates input instead of moving it. | Only Berry Bury Berry (Berry Buddies grow berries, in a tier chain) |
| **Fixed machine** | Stationary automation. | Grinders, conveyors and turrets (Can 'Em All); ship guns (No Asteroids); Auto Peel drums, Sack Gantry and Claw Crane (Potato Please); chutes, Pump and Pocket Bank (One Million Coins); Auto Pump (SHRED); Auto-Crane (SCRAPSCRAP); factory deck (Lost Bitcoin) |
| **Player-built logistics** | You place and route belts, splitters and machines yourself, Factorio-style. | Moon Sweepers (belts at $0.50/m, splitters, mergers, power grid), Lost Bitcoin (cranes, belts, sorting gates, 12 deck sections), Can 'Em All (conveyor sections to the seller) |

### Pressure: the "safe zone / danger zone" family

| Concept | Meaning | What the games call it |
|---|---|---|
| **Leash** | A resource that drains while you're away from base, so trips have a maximum length. This is the abstract version of SCRAPSCRAP's battery. | Battery and Wireless Charger pad (SCRAPSCRAP), light / stay out of the dark (Playrooms), suit air and the Lander (No Asteroids), line countdown per dive (Scale the Depths) |
| **Shift timer** | The day or shift ends on a clock and you must return or sleep. | Shift then blackout (Playrooms), day and sleep (Berry Bury Berry), workday of 60 s, extendable (Can 'Em All), WORK / BREAK / SLEEP cycle (CRACK), days to impact (No Asteroids) |
| **Failure penalty** | What you lose if the leash or timer runs out. | Drop carried loot (SCRAPSCRAP), lose cargo on blackout (No Asteroids), restart the day or lose the save on Hardcore (Playrooms), sedative and parasite explosions (CRACK) |
| **Hazard** | Things that threaten or disrupt. | The dark and the principal (Playrooms), egg reactions and Agitation (CRACK), solar flares and meteor showers (No Asteroids), explosive carrots (Quadrillion Carrots), grenades in potatoes and a storm (Potato Please) |
| **Work orders** | Directed objectives that gate progress, beyond "earn more". | Work Orders (CRACK), Journal objectives and the quota (Potato Please), Orders of the Day plus the 90-day deadline (No Asteroids) |

### Progression

| Concept | Meaning | What the games call it |
|---|---|---|
| **Spatial gate** | New areas open by key, door or level. | Area keys at 10–100 (Playrooms), field keys (Quadrillion Carrots), five vault levels (SHRED), sledgehammer wall layers (Berry Bury Berry), four fishing spots (Scale the Depths), elevator to the factory deck (Lost Bitcoin) |
| **Material layers** | Deeper or later material needs a stronger tool and pays more. | Hardness tiers from Deep Stone to Neutronium (No Asteroids), Layers 1–4 plus vehicles and oil (Lost Bitcoin), Shell → Membrane → Blight → Tissue → Calcite → Bone → Hatchite (CRACK), deeper bills (SHRED), line depth (Scale the Depths) |
| **Skill tree** | A branching upgrade graph rather than a flat shop. | Proficiencies with six branches (SHRED), 250+ nodes in seven paths (One Million Coins), 135 upgrades in six branches (Lost Bitcoin), Upgrade Matrix (Moon Sweepers), Skills Terminal tiers (SCRAPSCRAP), permanent tree (Can 'Em All) |
| **Second currency** | A second spendable currency, usually earned differently from the main one. | Floppy Discs and Memory Modules (SCRAPSCRAP), proficiency points (SHRED), Carrot Souls from Mandrakes (Quadrillion Carrots), Star Orbs (Berry Bury Berry), prestige points (Can 'Em All), rank points (Potato Please) |
| **Milestone bonus** | Completing an area grants a permanent ability or bonus. | Filling a ball pit unlocks Sprint and Crouch (Playrooms), clearing a field gives a local or global bonus (Quadrillion Carrots), climbing the Trash Tower unlocks a Scrap OS tier (SCRAPSCRAP) |
| **Prestige / NG+** | Reset for a permanent bonus. | Sell Your Factory for permanent points (Can 'Em All), Rewind: keeps orbs, buddies and tools, +25% growth each time (Berry Bury Berry), New Game+ next year with 2 permanent bonuses (No Asteroids), NG+ keeping robots (Quadrillion Carrots), REFILL lever keeping upgrades (SHRED) |

### Content and wrapper

| Concept | Meaning | What the games call it |
|---|---|---|
| **Bonus relic** | A collectible that grants a passive bonus. | Trinkets (SCRAPSCRAP), relics (SHRED, Selkie's) |
| **Collectible** | Found items with no stat value. | Sparrows and office items (Playrooms), figurines and targets (Quadrillion Carrots), tapes and Black Stars (Berry Bury Berry), museum Finds (No Asteroids), wrecks, cassettes and trophies (Lost Bitcoin), hats (SHRED) |
| **Authored ending** | A scripted finish, as opposed to "number reaches max". | The door at the vault bottom (SHRED), Freedom at Last (Can 'Em All), Forbidden Carrot Juice (Quadrillion Carrots), clock out (Playrooms), Wallet Found (Lost Bitcoin), the specimen (CRACK) |
| **Multiple endings** | More than one ending. | Berry Bury Berry (4), Potato Please (3 train lines), CRACK (2) |

---

## 2. The upgradeable parameters, abstracted

Across all 14 games, nearly every upgrade falls into one of 16 parameter families. "Game names" shows how the same lever is labeled in different games.

| Family | What it changes | Game names (examples) |
|---|---|---|
| **Harvest power** | How hard each action hits: fewer hits per item, or heavier and harder items become reachable. | Heavy Hands (SCRAPSCRAP), Pull Power (Quadrillion Carrots), Hit Power (No Asteroids), Steel Fist and damage (Can 'Em All), hook damage (Scale the Depths), Suction power and Carry strength (Lost Bitcoin) |
| **Harvest rate** | Actions per second. | Nimble Fingers (SHRED), Quick Grab (Playrooms), Pull Speed (Quadrillion Carrots), Tempo (No Asteroids), firing speed (Can 'Em All) |
| **Harvest area** | Items per action, width or radius. | Chain Scrap (SCRAPSCRAP), Ball Magnet (Playrooms), Wide Heads (Moon Sweepers), Increased Harvest and Digging Width (Quadrillion Carrots), Sweep (No Asteroids), Magnet radius (Lost Bitcoin) |
| **Reach** | How far away you can grab. | Long Arms (Playrooms), Suction Reach (Quadrillion Carrots), rod line length (Scale the Depths), suction range (Can 'Em All) |
| **Ability power** | Cooldown, size or count of burst moves. | Energy Blast's "Twice as Big" and "Three Cluster Bomblets" (SCRAPSCRAP), Cluster Bombs (Quadrillion Carrots), Ghost Hands (One Million Coins), Triple shot and Giant holes (Lost Bitcoin), Shockwave chance (Can 'Em All) |
| **Luck / crit** | Chance-based bonus yield. | Luck (No Asteroids, Quadrillion Carrots), Golden Berry % Chance (Berry Bury Berry), Lucky Hits and shiny chance (Can 'Em All), Stick luck (Lost Bitcoin) |
| **Carry capacity** | Load per trip. Present in every game. | Bag and Big Pockets, inventory 5 → 15 → 50, Cargo Hold, Vacuum tank, Backpack, Dust Compactor, Big Hopper |
| **Mobility** | Trip time. | Sprint, Double Jump, Jetpack (SHRED, Lost Bitcoin, No Asteroids), Gravity Boots, grappling hook and Pit lift (Lost Bitcoin), Bubble (Berry Bury Berry), Golf Cart (CRACK) |
| **Sink throughput** | How fast the sink accepts and pays. | Press Instantly and Queue Whole Inventory (SCRAPSCRAP), Wide Hopper (SHRED), Quick Deposit (One Million Coins), Quick Hands (Playrooms), Rapid Transfer (Moon Sweepers), Grinder Speed (Can 'Em All), Overclock (Potato Please), Furnace mouth and Auto hopper (Lost Bitcoin), the Hole growing (Berry Bury Berry) |
| **Auto-actions** | Removes a manual click or step without adding a worker. | Automatic Pickup (SCRAPSCRAP), Vacuum Collect (Playrooms), Auto Pump (SHRED), Hold to Pull and Automatic Boxing (Quadrillion Carrots), Auto Deposit (One Million Coins), Auto Packer (Moon Sweepers), Auto Rotate (Potato Please), Quick stash and Stick refill (Lost Bitcoin) |
| **Value per unit** | Money per item. | Carrot Price (+20%), Premium Cans (+200%), Refining (+6% per level), Market Contracts (+6%), Furnace efficiency (×1.15 per level), Streak Bonus, Ember streak |
| **Supply rate** | How fast new input arrives (renewable-source games only). | More creatures per truck (Can 'Em All), berry growth speed (Berry Bury Berry) |
| **Worker count** | How many units. | Up to 16 drones (SHRED), 1–8 collector drones and 1–20 scrap miners (Lost Bitcoin), Beacon "Number of Robots" (Quadrillion Carrots), gun slots 1–6 (No Asteroids), extra Auto Peel units (Potato Please) |
| **Worker stats** | Per-unit speed, capacity and power. | Cargo Cradles (SHRED), Plucker Pull Power and Hauler Move Speed (Quadrillion Carrots), Firepower, Caliber and Rate of Fire for all guns (No Asteroids), Drone speed and load (Lost Bitcoin), vehicle upgrades (Moon Sweepers) |
| **Leash length** | Time or energy away from base. | Battery Capacity (SCRAPSCRAP), Air Tanks at +13 s per level (No Asteroids), Longer Days and Slow Blackout (Playrooms), extend the day (Can 'Em All), line length (Scale the Depths) |
| **Detection** | Finding things. | Scanner (Playrooms, CRACK), Mineral Scanner (No Asteroids), Carrot Vision (Quadrillion Carrots), X-ray pulse and Stick finder (Lost Bitcoin), Night Vision Goggles (Moon Sweepers) |

**The pattern behind most upgrade lists.**
- Most lists are the four "trip" levers (carry, mobility, sink throughput, auto-actions) plus the three "harvest" levers (power, rate, area).
- Automation then duplicates those same levers per worker: worker speed, worker capacity, worker power.
- Specialized-role games go further and repeat the set for each pipeline step. Quadrillion Carrots has separate Plucker, Collector and Hauler stats; SCRAPSCRAP has four bot types.
- This is why a game can claim "100+ upgrades" while having only about 8 underlying levers.

---

## 3. Game-by-game overviews

Each overview follows the same order:

1. Loop
2. Currencies
3. Automation
4. Pressure
5. Progression and ending
6. Upgradeable parameters (everything the sources named)
7. Length

### SCRAPSCRAP: 6,022 reviews, 97% positive, $7.99, co-op up to 3

You are a robot cleaning a trash-covered planet. Built on physics, everything breaks.

- **Loop:**
  1. Punch junk (cars, tanks, fridges, TVs) into scrap.
  2. Collect it.
  3. The **Scrap Press** turns 10 scrap into 1 **trash cube**.
  4. Stack cubes on the **Power Press** to grow the **Trash Tower**.
  5. Climb the tower and scan the satellite to unlock the next **Scrap OS** tier, which opens more upgrades.
  - Chain: junk → scrap → Scrap Press → trash cube → Power Press / Trash Tower → currency and tier unlock.
- **Currencies:** three or four.
  - Trash cubes, which one guide calls **Power Cells**, generated at the Power Press. These are the main currency for player stats and abilities.
  - **Floppy Discs**, found in safes, puzzles and behind secret walls. Spent on robots and machines.
  - **Memory Modules (RAM)**, rare. Spent on advanced bots and the OS tier.
  - Trinkets are permanent passive bonuses, not currency.
- **Automation:** four specialized bot types.
  - Puncher Bots break junk.
  - Compact Bots press scrap into cubes.
  - Scrap Transport Bots move scrap to the press.
  - Power Hauler Bots carry cubes to the tower.
  - Bought at a Robots & Machines terminal. There is also an Auto-Crane.
- **Pressure:** a **battery leash**.
  - The battery drains away from the Wireless Charger pad and with punching.
  - At zero you shut down and drop your loot, then walk back to recover it.
  - Return-to-base teleport has a 5-minute cooldown. There is no day cycle.
- **Progression:**
  - Scrap OS tiers gate the upgrade terminal. Tougher junk (tanks, cars) appears later.
  - Robot mini-puzzles and colour-sequence panels guard stashes.
  - An "Overcharged Mode" starts with everything upgraded. No ending is described in the sources.
- **Upgradeable parameters (100+ claimed; named ones):**
  - Player:
    - Heavy Hands (punch power)
    - Battery Capacity
    - Double Jump
    - Increase Inventory (scrap)
    - Trash Cube Inventory
    - Chain Scrap (breaking one item damages its neighbours)
    - Automatic Pickup
  - Abilities:
    - Energy Blast: 30 s faster recharge, Twice as Big, Three Cluster Bomblets, Black Hole (which also presses scrap into cubes at 10:1)
    - Forward Pulse
    - Scrapyard Magnet
    - Ground Pound
    - Compact (press anywhere)
    - Return-to-base teleport
  - Press: Press Instantly, Queue Whole Inventory, 3x Scrap Press Batch.
  - Bots: Robot Teleport Home, Battery for Every Bot, Auto-Crane.
  - Trinkets (passive):
    - +1 press batch
    - double cube inventory
    - double transport and hauler inventory
    - extra battery
    - −5 s ability cooldown
    - area bot recharging
    - +2% punch and bot damage per upgrade owned
- **Length:** not stated. It has 14 achievements.

### Playrooms: 3,312 reviews, 98% positive, $6.99, single-player

Liminal horror in the style of the Backrooms. Return 200,000+ balls to eight ball pits before the lights go out.

- **Loop:**
  1. Start a shift at the computer (light.exe).
  2. Pick up balls (the bag starts at 50).
  3. Unload them into a **ball pit**. Balls count only when deposited; balls floating in the Poolroom don't count.
  4. Earn money.
  5. Spend it at skills.exe (hand skills), shop.exe (tools) and the key board (area keys).
  6. Get back to the start room before the lights go out.
  - Chain: loose ball → bag or vacuum → ball pit → money.
- **Currency:** money only (€). Area keys cost 10 / 25 / 50 / 60 / 90 / 100.
- **Automation:**
  - **Vacuum Robots**, which need a charging setup.
  - A fixed suction intake in the Waiting Area, fed with the Push Broom.
- **Pressure:** a **shift timer plus a light leash**.
  - When the shift ends, lights switch off one by one and something waits in the dark.
  - Area rules add hazards: no running in School corridors (the principal), answer the Office telephone.
  - Difficulty modes:
    - Cozy has no horror.
    - Normal: getting caught restarts the day.
    - Hardcore: getting caught deletes the save.
- **Progression:**
  - Six keyed areas: Waiting Area, Backroom, Poolroom, School, Office, Hotel.
  - Filling pits grants abilities: Pit 1 unlocks Sprint, another early pit unlocks Crouch.
  - One ending: fill all 8 pits and walk out the Playroom exit.
  - Collectibles: 20 Sparrows, 14 office items, a secret Whale.
- **Upgradeable parameters:**
  - Hand skills: Big Pockets (bag size), Long Arms (reach), Ball Magnet (extra balls per pickup), Vacuum Collect (hold to collect), Quick Grab (pickup speed), Quick Hands (unload speed).
  - Movement: Sprint Speed, Sprint Stamina.
  - Time: Longer Days, Slow Blackout.
  - Tools:
    - Push Broom (€15)
    - Ball Vacuum
    - Hand Vacuum (€50)
    - Scanner (€10, shows unstored balls through walls)
    - Vacuum Robots
  - An achievement exists for maxing every upgrade.
- **Length:** not stated. It has 30 achievements by the guide's count, while the store lists 45.

### SHRED A BILLION: 6,250 reviews, 96% positive, $6.99, co-op up to 4

A bank vault filled to the ceiling with exactly 1,000,000,000 banknotes. Feed them all to the shredder.

- **Loop:**
  1. Grab bills.
  2. Fill the bag.
  3. Carry it to the **Shredder**, or let the Auto Pump send a full bag.
  4. Get paid per bill.
  5. Buy shop upgrades (Tab).
  6. Level up to earn **proficiency points** for the Proficiencies tree (Q).
  - Chain: bill → bag → Shredder → money. Deeper bills are worth more.
  - The player runs back and forth between the pile and the shredder.
- **Currencies:**
  - Money.
  - Proficiency points, from levelling.
  - Relics (lasting bonuses, shown in a Finds display).
  - Golden Banknotes (delivered to a Gold Teller).
  - Boost bills (temporary stacking buffs).
- **Automation:**
  - Up to **16 drones** that mine and haul.
  - The **Auto Pump**, which auto-delivers a full bag.
- **Pressure:** none beyond carry and the shredder's throughput. There are speed achievements and Steam leaderboards for solo and co-op clears.
- **Progression:**
  - Five vault levels.
  - The tool ladder is unlocked through specific upgrades: Sticky Sleeves reveals the bucket, Clean Pour the shovel, Deep Strike the vacuum.
  - Clearing the vault yields a golden key that opens the door at the bottom.
  - Afterwards a REFILL lever refills the vault and keeps your upgrades. An "Act 2" vault three times the size, with gold bars and a smelter, was announced for late December 2026.
  - Hats are found in buried chests.
- **Upgradeable parameters (100+ claimed; named ones):**
  - Hands: Nimble Fingers (grab speed, up to +185.6%), Sticky Sleeves (unlocks the bucket).
  - Bucket: Clean Pour (unlocks the shovel).
  - Shovel: Deep Strike (unlocks the vacuum).
  - Vacuum: suction speed, reach and coverage.
  - Tools in general: money per action, tool speed.
  - Bag capacity.
  - Shredder: Wide Hopper (intake speed), Fine Shred (profit).
  - Drones: count up to 16, Cargo Cradles (capacity).
  - Auto Pump recharge.
  - Movement on terraces.
  - Five signature moves (effects not documented).
  - Proficiency branches: Hands, Bucket, Shovel, Vacuum, Shredder, Automation.
  - The hands-on note on this game, from report_3d_mechanics.md: many proficiencies are minor or redundant.
- **Length:** 3–4 hours for most players (the developer, via NeonLightsMedia). The speed achievement is under 3 h 45 m. It has 100 achievements.

### Can 'Em All: 5,155 reviews, 97% positive, $6.99, single-player

A factory that turns cute creatures into canned food. Dark comedy.

- **Loop:**
  1. A truck delivers creatures.
  2. Punch or shoot them until stunned.
  3. Grab them, or launch them with the Industrial Vacuum.
  4. Throw them into a **Grinder**: 2 cans per creature at base.
  5. Get the cans to the **seller tube** by hand, basket, vacuum or **conveyor**.
  6. Earn cash.
  7. Buy upgrades at the end of the workday.
  - Chain: creature → body → Grinder → can → tube → cash.
- **Currencies:**
  - Cash.
  - **Permanent upgrade points** (some guides call them gears), from selling the factory.
- **Automation:**
  - Extra grinders (machines 2–4).
  - Conveyor sections you lay yourself.
  - Corpse Roomba (moves bodies).
  - Automatic turrets.
  - Overnight processing after prestige.
- **Pressure:**
  - A **workday timer**: base 60 s, extendable to 1 min 45 s.
  - Creatures and cans are cleared overnight until the Cold Storage perk.
  - Ammo and fuel limits.
  - Debt locks the exit.
- **Progression:**
  - A weapon ladder: fists → bat → knife → pistol → SMG → AK → shotgun / chainsaw → RPG → flamethrower → machine gun.
  - **Prestige:** "Sell Your Factory" gives points for a permanent tree, then resets everything else.
  - Ending: buy every regular upgrade, then "Freedom at Last" ($666,666,666 in one guide), then walk out the exit.
- **Upgradeable parameters:**
  - Player: punch damage, melee speed, run speed, stamina, throw force, all-damage.
  - Weapons:
    - firing speed
    - ammo
    - start-of-day ammo
    - bullet return
    - explosive bullet chance
    - pellets
    - shot delay
    - bleed
  - Shockwave: damage, chance.
  - Vacuum: storage (150 → 250), suction range, firing speed, firing range.
  - Hole in One (10% bonus on direct shots).
  - Grinder: processing speed, capacity, extra machines.
  - Conveyor: length, speed.
  - Creature supply: more creatures, arrival rate, new creature types, shiny chance.
  - Economy:
    - Premium Cans (+200% value)
    - cans per creature (2 → 5)
    - can and money duplication
    - Smoked Meat (2×)
    - day length
  - Permanent tree:
    - Starting Cash
    - Profit Boost
    - Brute Force
    - Grinder Speed
    - Shiny Shipment
    - Luxury Cans
    - Lucky Hits
    - Death Touch
    - First Blood
    - Damaged Delivery
    - Cold Storage
  - Also a slot machine.
- **Length:** not stated. It has 12 achievements.

### Quadrillion Carrots: 2,106 reviews, 90% positive, $5.99, single-player

Huge carrot fields around a central barn hub.

- **Loop:**
  1. Pull or dig carrots.
  2. Collect the loose ones.
  3. Box them.
  4. Haul them to a blue **sales pipe** (0.25 coins per carrot).
  5. Sell a key field completely to get its **key**, which opens another region.
  6. Catch fleeing **Mandrakes**, carry them to Ancient Stones, and get 1 **Carrot Soul** each.
  - Chain: planted carrot → uprooted → collected → boxed → hauled → sales pipe.
- **Currencies:**
  - Coins.
  - Carrot Souls, spent on capstone abilities.
  - Keys and Propellers are rewards.
- **Automation:** three specialized robots, one per pipeline step. You repair them where you find them.
  - **Plucker** (pulls carrots, 450).
  - **Collector** (gathers loose carrots and packs boxes, 450). It can be fitted with Propellers to fly.
  - **Hauler** (delivers boxes and sells them, 1,000).
  - The **Beacon** (5,000) summons robots to a spot. Instant Call teleports them.
- **Pressure:**
  - Explosive carrots charge at you.
  - Mandrakes flee and rebury.
  - No timer.
- **Progression:**
  - Regions: Skylight Field, Terraced Hills (88,500 carrots), The Clearing (42,000), Hidden Pass, Leaping Heights, The Maze, The Mesas, The Cave, The Great Gate (154,000).
  - Fully selling a field grants a local or global bonus (for example +5% global Pull Power).
  - A barn safe with a per-save symbol code holds the Air Strike.
  - Ending: fill the stones, enter the portal, free the chained orbs, open the final gate, drink the Forbidden Carrot Juice.
  - NG+ carries robots and upgrades over.
  - 10 figurines and 25 targets to find.
- **Upgradeable parameters:**
  - Player:
    - Hold to Pull
    - Pull Power
    - Pull Speed
    - Increased Harvest (1 → 2 → 3 per pull)
    - Inventory (5 → 15 → 50 → more)
    - Automatic Boxing
    - Sprint
    - Jump Height
    - Double Jump
    - Luck
    - Carrot Vision
    - Fountain buff duration and cooldown
  - Tools:
    - Pitchfork: power, speed, width, length, toss distance, then Harvest Wave.
    - Rake: speed, power, coverage, then Carrot Stream.
    - Vacuum: capacity, radius, reach, then Turbo Motor.
    - Grenade Launcher: radius, rate, accuracy, range, then Cluster Bombs.
    - Air Strike: radius, width, length, frequency, then Cleanup Crew drones.
    - Boomerang: radius, rate, distance, speed, then Barrage.
    - Hands: Explosive Strike.
  - Robots:
    - Plucker: power, amount, speed, move speed, capacity.
    - Collector: move speed, capacity, collect speed.
    - Hauler: move speed, loading speed, capacity.
    - Beacon: robot count (8 levels), arrival speed, work speed.
  - Economy: Carrot Price, sales-point Unlock Radius.
- **Length:** not stated. It has 32 achievements.

### One Million Coins: 2,439 reviews, 92% positive, $2.49, single-player

A vault holding exactly 1,000,000 coins. Billed as a short, focused game.

- **Loop:**
  1. Scoop coins.
  2. Carry them to the **deposit station**.
  3. Spend in a **250+ node skill tree** with seven paths.
  4. Restore bunker infrastructure (deposit stations, cargo lifts, conveyors) as you dig deeper.
  - Chain: coin → bag → deposit → funds. Chutes and a portable bank collect automatically.
- **Currency:** coins. The speedrun guide also talks about "upgrade points", and how they relate to coins is unclear.
- **Automation:**
  - Wall Chutes.
  - **Pocket Bank** (30 → 150 coins/s, has a range, you drag it along).
  - Magnet.
  - Pump.
  - Auto Deposit.
- **Pressure:** a full bag interrupts collection, and the Pocket Bank has a range. No timer except a speedrun leaderboard.
- **Progression:**
  - Sections of the pile (middle, top, sides, elevator areas) open onto four outer shafts.
  - Ending: empty the bunker.
- **Upgradeable parameters:**
  - From the store page: movement, reach, collection speed, tool strength, capacity (pouches, backpacks), deposit rate.
  - From the guide:
    - Bag Capacity
    - Quick Deposit
    - Two at a Time
    - Efficient Delivery
    - Wall Chutes and further chutes
    - Chute Overdrive
    - Pocket Bank
    - Pump
    - Magnet
    - Auto Deposit
    - Hand ability tree: Flow, Ghost Hand 1, Ghost Hands
- **Length:** about 2 hours (store). Optimized runs take 33–58 min. It has 16 achievements, including "Time Is Money" for a leaderboard time.

### Berry Bury Berry: 9,921 reviews, 98% positive, $7.99, single-player

Surreal psychological horror (no jumpscares) in an accursed garden. Grow berries and throw them into a hole.

- **Loop:**
  1. **Berry Buddies** grow berries.
  2. Pick them.
  3. Toss them into **the Hole** for money.
  4. Spend on upgrades and tools.
  5. Spend **Star Orbs** at the Star Wand to advance buddies through higher-tier berries.
  6. Days end with sleep. The guides don't give a day length.
  7. **Rewind** to restart the farm.
  - Chain: buddy → berry → Hole → money. The Hole itself grows, up to 19 levels per one guide, and later swallows gnomes, benches and cars.
- **Currencies:**
  - Money, which resets on Rewind and caps at 2,000,000.
  - Star Orbs, which persist.
  - Black Stars (7, from puzzles) and 13 cassette tapes are collectibles.
- **Automation:** the only **producer** design in this set. Buddies create input rather than moving it. Buddy types advance in a tier chain.
- **Pressure:** the day cycle. Some puzzles reset until the next day.
- **Progression:**
  - The sledgehammer breaks wall layers to open the map. The Chainsaw blends fruit and cuts false walls. The Bubble floats you across gaps. Hole Movement lets you move the Hole. The Vacuum collects orbs.
  - **Rewind** keeps orbs, buddy upgrades and tools, and adds +25% global growth speed each time.
  - **Four endings:**
    - Star Key / 5M orbs
    - all 7 Black Stars plus the PC
    - the Dark Fruit at 10,000 orbs
    - eat every gnome
  - Many puzzles: Tile, Radio Math, Smoothie, Trophy, Push Pin, Taxi.
- **Upgradeable parameters (named):**
  - Berry Picker
  - Golden Berry % Chance
  - Berry Chooser
  - buddy tier advancement (Star Wand)
  - Pumpkin Buddy max / Dark Berry Buddy
  - Hole size and Hole Movement
  - Sledgehammer tiers
  - Chainsaw
  - Bubble
  - Vacuum
  - Rewind growth bonus
  - The store page mentions an "expansive upgrade tree", which isn't fully documented.
- **Length:** any ending in under an hour is possible on a strong Rewind (the Sugar Rush achievement). The 5M-orb ending takes 10–15 Rewinds. It has 61 achievements.

### Moon Sweepers: 18,942 reviews, 82% positive, $8.99, co-op up to 16

The whole Moon is covered in dust, and you start with a toothbrush.

- **Loop:**
  1. Brush dust off hexes. A fully cleaned hex pays a bonus.
  2. When the tool container fills, pack the dust into a **capsule** (Q).
  3. Carry it to the **Depot**.
  4. Get paid.
  5. Buy tools, perks and buildings.
  6. Automate with conveyors and robots.
  - Chain: dust → tool container → capsule → (optional Pressure Chamber → Moon Sand at 3×; Stone Press → Moonstone at 7×) → Depot.
- **Currency:** dollars only.
- **Automation:** the most factory-like game in the set.
  - Packager ($100).
  - Conveyors ($0.50/m, 30 m sections; splitters, mergers, loops).
  - Robot Vacuum Mk I and Mk II (clean 19 or 37 hexes around their dock).
  - Garage vehicles, from the Push Sweeper ($300) to the Mega Vacuum Rover ($6,000, 3,000 kg).
  - **J.O.O.N.A.S.** ($20,000, roams and cleans the nearest dirty hexes) with a Capsule Catcher.
  - Solar power (3–7.5 kW posts) and batteries. Machines need 10–18 kW.
- **Pressure:**
  - Day and night, which affects solar power.
  - No timer, leash or danger in the sources.
- **Progression:**
  - An open map of hexes, regions and 12 stations with teleport panels.
  - Flags ($100) and survey sites ($250).
  - No ending in the sources. The final achievement is cleaning 100% of the Moon.
- **Upgradeable parameters:**
  - Suit and player:
    - Gravity Boots ($250)
    - Forward Jetpack ($300)
    - Servo Stride (speed)
    - Night Vision Goggles ($350)
    - helmet lighting
    - Tool Belt slots (up to 6)
  - Tools:
    - Toothbrush (0.5 kg, 12 cm)
    - Nail Brush
    - Hand Brush
    - Household Broom ($25; container to 6 kg)
    - Wide Broom
    - Extra Wide Broom ($150, 12 kg, 98.8 cm)
  - **Upgrade Matrix** (Containers / Cleaning / Suit / Logistics / Economy):
    - Wide Heads (+8% width)
    - Dust Compactor (+15% capacity)
    - Auto Packer
    - Servo Stride
    - Rapid Transfer
    - Market Contracts (+6% payout)
    - Supplier Network (5% discount)
    - Region Bounty (+$15 per region)
    - Lunar Exchange ($2,500)
  - Ride-on Sweeper ($10,600 to max):
    - Tuned Motors
    - Big Hopper
    - Turbo Kit
    - Cruise Control
    - Suction Control
    - Quick Release
    - Floodlights
- **Length:** not stated. It has 33 achievements.

### Potato Please: 5,034 reviews, 91% positive, $9.99, single-player

A Soviet-style army kitchen. Peel a mountain of potatoes with knife physics.

- **Loop:**
  1. Carry potatoes to the bench.
  2. **Peel** them by hand (press too deep and you waste potato).
  3. Drop them in the **chute** (some guides call it a water bucket).
  4. Get paid.
  5. Buy tools and machines at the supply window.
  6. Spend Journal rank points on skills.
  - Chain: outdoor pile → sack → bench or peeling machine → chute → money. The overall goal is a cumulative quota of 60,000.
- **Currencies:** money and rank points.
- **Automation:** a machine ladder that automates each step in turn.
  - Kitchen Table (12).
  - Crank Peel Machine (20).
  - Auto Peel Machine (280).
  - Sack Gantry (280, feeds the machines).
  - Sack Cableway (1,250, outdoor to bunker).
  - Claw Crane (2,100).
  - Crane Autopilot.
  - Potato Vacuum (holds 1,000).
  - Overclock (1,400, 2× drum speed).
  - A puppy you feed helps too.
- **Pressure:**
  - Grenades hidden in potatoes.
  - A storm freezes the pile (thaw it with a flamethrower).
  - Cold and coughing.
  - Hard Mode halves pay and removes peel forgiveness.
- **Progression:**
  - Journal objectives gate the larger work area and the machines.
  - Story beats: resistance notes in potatoes (report them or keep them), letters.
  - **Three train endings:** Northern Front, Varenka, Western Industry.
- **Upgradeable parameters:**
  - Rusty Knife (0.30)
  - Steel Knife (2.70)
  - Peeler
  - Carry Capacity
  - Wheelbarrow
  - Packaging (sack from the pile)
  - Journal skills: Stamina, Tremor Treatment (3 levels), Auto Rotate
  - Medication
  - Winter Coat
  - Streak Bonus and Streak Clock
  - Every machine above, plus gantry, cableway and crane speed levels
- **Length:** not stated. It has 20 achievements.

### CRACK: 4,236 reviews, 93% positive, $7.99, co-op up to 4

A giant egg sits in a corporate lab. Crack it open; don't ask questions.

- **Loop:**
  1. Read the active **Work Order**.
  2. Excavate that layer: pickaxe to crack the shell, chisel when it flashes white.
  3. Fill a bucket (20 pieces).
  4. Deposit it at the **Resource Depot** with your badge.
  5. Earn money.
  6. Buy tools.
  7. Sleep before the cycle ends.
  - Chain: shell layer → bucket → Depot terminal → money and Work Order progress.
- **Currency:** money (separate wallets in co-op, with a transfer device). The materials (Shell, Membrane, Blight, Tissue, Calcite, Prime Tissue, Bone, Hatchite) are deposit targets.
- **Automation:** **Workbots** ($100+). They break down and need repair, and a guide groups them as collectors, drones and repairs. There is also a Golf Cart.
- **Pressure:** the heaviest in the set.
  - A WORK / BREAK / SLEEP cycle of a few real minutes. Staying out means sleep gas.
  - The egg's **Agitation** meter, with reactions: flooding, tentacles, parasites, tremors, magnetic fields, pressure ruptures, power failures, regrowth.
  - Sedation by labCAPTCHA mini-puzzles, three per cycle.
  - Chill Mode was patched in.
- **Progression:**
  - Work Orders unlock catalogs and rooms.
  - You build scaffolding from parts.
  - A Redacted security room has a 6-digit code.
  - **Two endings:** hand the specimen to the company, or let it escape via a hidden exit.
  - An "Incremental Mode" free update (a new lab, endless) was announced for late November. The source describing 12 eggs couldn't be read.
- **Upgradeable parameters:**
  - Pocket slot.
  - Bucket sizes.
  - Golf Cart ($25, Tier 2 $50).
  - Shovel Mk I ($13), Mk II, Mk III.
  - Jackhammer.
  - Blowtorch.
  - Dynamite Mk III.
  - Scanner (depth, sensitivity, marker duration).
  - Workbots and Workbot upgrades.
  - Morale pills (temporary).
- **Length:** not stated. It has 40 achievements by the guide's count, while the store lists 60.

### No Asteroids: 4,211 reviews, 94% positive, $7.99, co-op up to 8

A 5,000,000 m³ asteroid hits Earth in 90 days. Dig it apart, with satirical news from Earth along the way.

- **Loop:**
  1. Fly the **Lander** down.
  2. Dig while your **air** lasts.
  3. Minerals go to the Lander cargo.
  4. Fly back.
  5. Sell at the **Trade Terminal** (prices swing daily and drop if you flood the market).
  6. Buy upgrades and **ship guns**. The guns fire at the asteroid on their own during each shift.
  - Chain: rock → minerals → Lander hold (Compactor) → Trade Terminal. Gun ore goes into the Ship Hold via the Tractor Beam.
- **Currency:** credits only (shared in co-op).
- **Automation:**
  - Nine **ship guns**, from Turret ($500) to Collapsar ($1.2M). Duplicates cost 2.5× each.
  - Shared gun stats: Firepower, Caliber, Rate of Fire.
  - Six mounting slots.
  - Drones: Digger, Prospector, Oxygen, Sapper.
  - Mining Rigs.
  - In the example clear, guns did about 65% of the digging.
- **Pressure:**
  - The **air leash**: running out means blackout and lost cargo.
  - The 90-day deadline.
  - Solar flares and meteor showers.
  - Hard mode, a No Rush toggle and a No Blackouts option.
- **Progression:**
  - Hardness layers from Regolith to Core Metal, with a Strange Matter core.
  - Landing sites.
  - Museum Finds.
  - Ship-cleaning perks.
  - After the contract, further asteroid "clients": Die, Burger, Popcorn, Big Guy.
  - **NG+** (next year, a bigger asteroid, pick 2 of 3 permanent bonuses).
- **Upgradeable parameters:**
  - Suit:
    - Air Tanks (12 levels, +13 s each)
    - Jetpack (12)
    - Tether (4)
    - Mineral Scanner (6)
    - Searchlight (3)
    - Boots (10)
    - Headphones
  - Lander: Cargo Hold, Compactor (6), Landing Navigator ($1,500), Hop.
  - Tools: Pickaxe, Sledgehammer (500), Drill (2,000), Laser (42,000), Plasma Cutter, Missile Swarm, Lance, Slicer.
  - Shared tool stats (20 levels each): Hit Power, Tempo, Sweep, Luck.
  - Drones: Digger power, speed and swarm; Prospector; Oxygen; Sapper.
  - Charges: Blast Radius, Stock.
  - Trade: Refining (20 levels, +6%), Buyers (10).
  - Engineering: 9 guns, Firepower / Caliber / Rate of Fire (10 each), Ship Hold, slots 2–6, Tractor Beam, Air Generator.
- **Length:** 6–9 hours solo (store). It has 77 achievements.

### Scale the Depths: 2,675 reviews, 90% positive, $9.99, single-player

A tiny robot fishmonger on a boat serves mythical customers such as Nessie. Grew out of a game-jam entry.

- **Loop:**
  1. Steer the hook down and ram fish (the line runs on a countdown).
  2. Pick up the catch.
  3. **Scale** it with mouse drags (too fast damages it).
  4. Serve the right customer their favourite fish for tips.
  5. Buy gear.
  6. Go deeper.
  - Chain: fish → hook → scaling station → customer → coins.
- **Currency:** coins.
- **Automation:** none found.
- **Pressure:**
  - The **line countdown** works as the leash.
  - Damaging scales lowers the sale value.
  - The wrong customer pays less.
- **Progression:**
  - Four locations: Loch Ness, Outer Banks, Point Nemo, one unnamed.
  - Depth is gated by line length.
  - Levers, secret passages, messages in bottles, artifacts and lore notes.
  - No ending is described.
- **Upgradeable parameters:**
  - Rod line length (depth).
  - Rod speed.
  - Hook damage (armored fish).
  - Bait.
  - Knife (butter knife up to zweihander; wider timing windows).
  - Storage bucket.
  - Boats.
  - Cosmetics.
- **Length:** about 1.5 h per area for everything, so about 6 h (IG review). It has 45 achievements.

### Selkie's Salvage&Co.: 1,699 reviews, 99% positive, $7.99, single-player

A flooded planet. Fish garbage out of the ocean with physics and grind it down. A short game.

- **Loop (store text):**
  1. Fish up scrap.
  2. Grind it down.
  3. Buy upgrades to fish faster.
  4. Find relics.
  - Chain: hooked scrap → grinder → upgrades.
- **Relics** are found by exploring and give "game-changing" bonuses. Shooting garbage also counts as grinding it.
- **Upgrades (reviews):** fishing capacity, carry capacity, speed, and new tools.
- No guides exist, so most matrix cells are "?". A reviewer called it a small, focused game rather than a time sink.

### Lost Bitcoin: 1,658 reviews, 85% positive, $7.99, co-op up to 4

Your Bitcoin wallet's USB stick is somewhere under a giant junkyard.

- **Loop:**
  1. Collect scrap by hand, vacuum or magnet.
  2. Carry or blow it into the **furnace**.
  3. Get coins (piece value × Furnace efficiency).
  4. Buy upgrades in a 135-node tree.
  5. X-ray for crates and safes.
  6. Read USB sticks at the computer (coins, or nothing, or the wallet).
  7. Optionally build a **factory** on the deck above.
  - Chains:
    - Basic: scrap → furnace → coins.
    - Factory metal line: crane → belt → sorting gate → Shredder → Smelter → Rolling mill.
    - Factory plastic line: Shredder → Melt press → Extruder → 3D printer.
    - Then Assembly plant → Device plant (Mini-Bot, Arcade machine, Mini excavator) → Loading dock sale.
- **Currency:** coins.
  - USB sticks are the win condition.
  - Keys open safes.
  - Factory goods feed the **Tool forge**, which builds the Maw and the Scrap Colossus.
- **Automation:**
  - Collector drones (1–8).
  - Scrap miners (1–20; press cubes, shoot them down a relay chain).
  - A repairable robot that handles finds.
  - Oil pumps.
  - Cranes.
  - The whole factory.
  - Inferno and Hyper drones.
  - The Scrap Colossus.
- **Pressure:** none. Constraints are lift weight, tank and backpack size, and depth (the floor is at 98 m).
- **Progression:**
  - Layers: household scrap → magnetic metal → rubble and non-ferrous metal → vehicle graveyard → oil → floor.
  - Five buried wrecks: ship, rocket, submarine, tank, plane.
  - Ending: read the real stick ("Wallet Found"). Then keep playing to Spotless or Bought It All.
- **Upgradeable parameters (all 135, by branch):**
  - **Player (13):**
    - Backpack
    - Appraiser's eye
    - Quick stash
    - Carry strength
    - Throw & magnet shot
    - Walk speed
    - Jump power
    - Jetpack
    - Hook boost
    - Auto boost
    - Endless jetpack
    - Head lamp
    - Daylight
  - **Tools (44):**
    - Grappling hook: hook, speed, scope, reach, Pit lift, Hook grip, More ropes.
    - Strength and cutting: Muscles, Hydraulic muscles, Cutting torch, Torch speed.
    - Explosives and oil: Explosive charge, Faster reload, More charges, Oil pump, More pumps, Stronger pump, Drum launcher, Launcher power, Slime chain.
    - Magnet: Magnet, capacity, strength, radius, Eddy current coil, Magnet switch.
    - Vacuum:
      - base: Scrap vacuum, Vacuum tank, Suction power, Turbo vacuum
      - black holes: Black hole, Black hole shot, Triple shot, Giant holes
      - vehicles and wrecks: Vehicle vacuum, Wreck vacuum
      - blow-out: Blow-out speed, Multi nozzle, Ember streak
      - finders: Gold vacuum, Finds vacuum
      - late: Sky beam, Sky beam turbo, Tube mail turbo
  - **Furnace (7):**
    - Furnace efficiency (15 levels, up to ×3.25)
    - Furnace mouth
    - Auto hopper
    - Hopper range
    - Stick guard
    - Radio
    - Walkman
  - **Automation (31):**
    - Drones:
      - Collector drone
      - Drone speed
      - Drone load
      - Factory drones
      - Inferno drones
      - Hyper drones
    - Scrap miners:
      - Scrap miner
      - Miner speed
      - Press chamber
      - Cube store
      - Miner reach
      - Miner hydraulics
    - Suction bombs: Suction bomb, Bomb battery, Bomb vortex.
    - Stick handling: Stick collector, Big stick compartment, Stick station, Stick storage, Stick recall.
    - Relay: Relay chain, Wall mount, Launcher range, Sky shot, Dual function.
    - Robot:
      - Stick scanner
      - Turbo scan
      - Finds mat
      - Bigger bin
      - Robot hydraulics
      - Robot paint
  - **Search (14):**
    - X-ray pulse
    - Pulse range
    - Pulse battery
    - Stick, Wreck, Trophy, Safe and Gold finders
    - Crate cracker
    - Multi-reader
    - Stick bundle
    - Stick refill
    - Stick luck
    - Scan streak
  - **Factory (26):**
    - Elevator
    - Vault and Bigger vault
    - Stick dispatch
    - Metal line: Smelter, Rolling mill
    - Plastic line: Melt press, Extruder, 3D printer, Print designs
    - Assembly plant, Device plant
    - Tool forge, Scrap Colossus
    - Refinery, Drum feed
    - Splitter, Conveyor bridge
    - Factory belts, Machine speed
    - Cranes: Crane speed, Crane license, Crane filter, Crane cable, Deep crane cable
    - Deck section
  - Maxing every level costs about 3.0 billion coins in total.
- **Length:** not stated. It has 44 achievements.

---

## 4. The matrices

![Feature matrix](output/deepdive_3d/mechanics_matrix/feature_matrix.png)

![Upgrade-parameter matrix](output/deepdive_3d/mechanics_matrix/upgrade_matrix.png)

*Rows are sorted by review count. Blue = present, pale = not found in the sources, ? = sources too thin or conflicting. The hand codes are in `labels/mechanics_3d_features.csv` and `labels/mechanics_3d_upgrades.csv`. Regenerate with `python -m steaminc matrix`; per-column counts are in `output/deepdive_3d/mechanics_matrix/`.*

### What the matrices show

**What every game has.**
- Every game has a sink you walk to and a carry limit.
- 12 of 14 have collectibles; Can 'Em All has only hidden achievements, and One Million Coins is unclear.
- 12 of 14 have a tool ladder. SCRAPSCRAP uses abilities instead, and Berry Bury Berry uses buddies.
- Carry capacity and sink throughput are upgradeable almost everywhere.
- These are the shape of the genre, not a differentiator.

**What splits the field: the "pressure" columns** (leash, shift timer, failure penalty, hazards, work orders).
- **Heavy (4–5 of the 5):** Playrooms, CRACK, No Asteroids. All three are tense or horror-tinged.
- **Light (1–2):** SCRAPSCRAP (battery leash and loot drop), Can 'Em All and Berry Bury Berry (day timer), Scale the Depths (line countdown), Quadrillion Carrots (explosive carrots), Potato Please (grenades and the quota).
- **None:** SHRED, Moon Sweepers, One Million Coins, Lost Bitcoin and, as far as the sources show, Selkie's. These are pure "number goes down" games.
- All three groups include games with 4,000+ reviews. Pressure is a tone choice, not a requirement.

**Rare designs.**
- **Producer units:** only Berry Bury Berry. It is also the second most-reviewed game and among the highest rated.
- **Customers with preferences:** only Scale the Depths. This one isn't a matrix column, since only one game has it.
- **Player-built logistics:** only Moon Sweepers, Lost Bitcoin and Can 'Em All.
- **Multiple endings:** Berry Bury Berry, Potato Please, CRACK.
- **Leaderboards / speedrun framing:** SHRED, One Million Coins.

**More systems doesn't mean more reviews.**
- Counting the blue cells per game against log reviews gives a Spearman ρ of +0.14 (p = 0.64) for features and −0.14 for upgrade families. Neither is distinguishable from zero.
- No Asteroids has the most features (20) and sits mid-pack.
- Selkie's has the fewest (4, partly because of thin sources) and the best rating, 99%.
- Moon Sweepers leads on reviews with a middling feature count. It has no pressure and no ending, but has 16-player co-op. It also has the lowest rating (82%) of the 14.
- This matches the finding in [report_3d_mechanics.md](report_3d_mechanics.md) across all 2026 3D games: complexity is unrelated to reviews.

## 5. Hits vs low-review games of the same format

The matrices above show only hits, so they can't say whether hits do anything differently. This section codes the same columns for 20 low-review games of the same format and compares the two sets.

### How the comparison set was picked

- **Pool.** Games tagged First-Person plus Incremental, Idler or Clicker, released August–November 2026, paid, with 10–130 reviews by the 2026-12-15 snapshot.
  - Each store blurb had to describe the same loop as the hits: physically gather, break or process items, cash them in, upgrade.
  - Tidy-up sorting games (every item has one right shelf) were left out, along with shooters, gambling sims and story games.
  - 29 games qualified. The pool is in `labels/mechanics_3d_comparison_pool.csv`.
- **Sample.** 20 were drawn at random (numpy seed 2026), so the picks aren't mine.
- **Not too young to judge.** Most are 3–6 weeks old, but so are most hits: Lost Bitcoin had 1,658 reviews at 11 days old. Age doesn't explain 11–109 reviews.
- **Ratings are lower too.** The median is 80% positive, against 93.5% for the hits.

### Sources and the coverage problem

- These games have no wikis or guides. Each was coded from its store text plus the top-rated English reviews on its Steam Community page, about 10 per game (4 for CYCLE01, 5 for Sea to Land).
- The hits were coded from full guides. That's a problem: a guide lists every upgrade and system, while a store page and 10 reviews mention only the headline ones. Comparing the two directly would credit the hits with systems simply because more was written about them.
- **The check.** All 34 games were coded a second time from their Steam store text alone, using the same columns (`labels/mechanics_3d_features_storeonly.csv`). That puts both sets on the same kind of source.
  - One remaining weakness: I had already read guides for the hits, which may have colored how I read their store text.
  - Upgrade families weren't re-coded this way, because store pages rarely list upgrades.

![Mechanics, hits vs comparison set](output/deepdive_3d/mechanics_matrix/feature_matrix_vs_comparison.png)

![Upgrade families, hits vs comparison set](output/deepdive_3d/mechanics_matrix/upgrade_matrix_vs_comparison.png)

### The result: the big gap is mostly source depth

| Count per game (median) | Hits (n = 14) | Comparison (n = 20) | Mann-Whitney p |
|---|---|---|---|
| Mechanics, full sources | 13.5 | 7 | < 0.001 |
| Upgrade families, full sources | 10 | 3 | < 0.001 |
| Mechanics, store text only | 6 | 5 | 0.13 |

- With full sources, the hits seem to have about twice as many mechanics and three times as many upgrade families.
- With both sets coded from store text, that shrinks to 6 vs 5, which could easily be chance.
- The upgrade-family gap can't be checked the same way. It should be read as mostly the same artifact: guides list every upgrade, and reviewers name only a few.
- **Conclusion:** hits are not clearly more complex. This agrees with the within-hits result above (ρ ≈ 0) and with [report_3d_mechanics.md](report_3d_mechanics.md).

![Feature prevalence, store text only](output/deepdive_3d/mechanics_matrix/feature_prevalence_storeonly.png)

### Column by column

With 31 columns and these sample sizes, a few differences are expected by chance alone. The adjusted q-values below correct for that (Benjamini–Hochberg across the 31 columns). Shares leave out "?" codes.

- **Tool ladder is the one that holds up.**
  - Store text only: 12 of 14 hits (86%) against 7 of 20 comparison games (35%), p = 0.005, q = 0.16.
  - Full sources: 12 of 14 against 8 of 16.
  - Hits advertise a visible sequence of tools, each obviously bigger than the last (hands → bucket → shovel → vacuum). Many comparison games keep one tool and upgrade its stats, or name generic "upgrades".
  - Reviewers of the comparison games complain about this directly: GRASS.EXE is "mostly one tool for the whole game", and in Too Many Balls and AMMO DUMP upgrades run out or max out quickly.
  - It's still one column out of 31 with q = 0.16, so treat it as a lead, not a finding. It does match [report_3d_mechanics.md](report_3d_mechanics.md), which found the same pattern in store pages of the top 30 3D games of 2026: the winners mostly clear a finite pile with an escalating tool ladder.
- **Collectibles lean toward hits** (43% vs 15% on store text; 12 of 13 vs 7 of 20 on full sources) but aren't significant on store text (p = 0.12).
- **Automation does not separate the sets.** On store text, the comparison games mention worker bots (40% vs 29%) and fixed machines (55% vs 36%) *more* often than hits do. Just Kukuruza, Bean in a Ball Pit and Beellionaire are as automated as any hit and still sit at 20–71 reviews. Automation is the genre's baseline, not a differentiator.
- **Pressure doesn't separate them either.** Shift timers, hazards, failure penalties and work orders are about as common in both sets. Grind Up, CYCLE01 and Billion Egg Farm all have daily quotas or night raids.
- **Columns that depend on the source** (prestige, value-add paths, 2+ currencies, material layers) show large gaps with full sources and none on store text. Prestige appears on no store page in either set; guides reveal it. Don't read these gaps as real.

### What the comparison games' reviews complain about

These complaints come from about 10 reviews per game. The hits' reviews were read later with a larger sample (20 per game, [next section](#what-the-hits-reviews-complain-about)), so compare the two loosely.

- **Too short, or progression runs out.** Grind Up took one reviewer about 40 minutes. Too Many Balls was maxed out in about 30 minutes. Hammer these nails!, A Game About Picking Fruits and AMMO DUMP take about 1.5 hours each. Bean in a Ball Pit hits a ceiling within the first hour. Some hits are also short (One Million Coins runs about 2 hours), so short alone doesn't sink a game.
- **Bugs and performance:** 12 of 20. Examples include Crypto in a Haystack's Chapter 2 lag, the stuck crews in Sea to Land, 7 FPS in Bean in a Ball Pit, and achievements that don't work in At Once, My Lord!.
- **AI-art accusations:** 4 of 20 (Beellionaire, Space Numbers Go Up, GRASS.EXE, Billion Egg Farm).
- **Feedback that undercuts the loop.** Beellionaire pays less per liter as the jar fills. Hammer these nails! pays the same for small and large projects. Just One More Coin's coins are a textured mass with no physics. These complaints are about the core action not feeling good, more than about missing systems.

### What the hits' reviews complain about

For each of the 14 hits, 20 English reviews were read on Steam Community, 10 from the "top rated" sort and 10 from "most recent", on 16 Dec 2026. Criticisms were collected from negative reviews and from the caveats in positive ones.
- **Not a measure of the rating.** "Top rated" means most voted helpful, and detailed negative reviews get voted up. So the share of negative reviews in these samples (SHRED 7 of 20, Moon Sweepers 12 of 20) is far above the games' actual ratings (96% and 82% positive).
- **Rough counts.** A count like "5 of 20" shows how prominent a complaint is, not how common it is among all players.

| Game | Negative in sample | Main criticism | Also raised |
|---|---|---|---|
| Moon Sweepers | 12 / 20 | Content runs out long before the moon does: everything is unlocked after roughly 2–10 hours with about 99% of the moon still to clean, and what's left is waiting for robots (10 reviews) | Robots and vehicles too slow; FPS collapses as robots multiply (3); bugs and janky conveyors (5); feels unfinished (5); "vibe-coded" accusations (4) |
| SHRED A BILLION | 7 / 20 | Suspected undisclosed AI-generated content, and suspicion that the rating is inflated (all 7 negative reviews) | Upgrades that make no sense (a 25% and a 0.25% bonus at the same price), a skill tree of near-identical "+X%" nodes, nothing to spend on late; short (about 3–4 hours) |
| Potato Please | 7 / 20 | The peeling stops being the game: later tasks become repetitive hold-a-key or hauling chores (5) | New tools make old ones obsolete; short (2–4 hours) for $9.99 (value complaints: 2); weak, abrupt story |
| Lost Bitcoin | 5 / 20 | AI-generated music, textures and text (6, including some positive reviews) | Grindy late game of holding the vacuum (4); weak factory section (4); upgrades that make no sense (3); performance drops as the yard fills |
| Scale the Depths | 4 / 20 | Upgrades and money reset in each new area (5) | Repetitive loop (5); only 4 areas, too short (3); fish-cleaning busywork; hard to see customers' preferences |
| Quadrillion Carrots | 4 / 20 | The title: there are about 0.3–1 million carrots, not a quadrillion (9) | Ends after about 6 hours with nothing to spend on (3); New Game+ just repeats; the vacuum makes other tools and bots obsolete |
| One Million Coins | 3 / 20 | Very short: 100% in under 1–3 hours (5) | Mostly holding the mouse button; perks that duplicate or break the cap; AI-written accusations (2); a crash that reset progress |
| SCRAPSCRAP | 1 / 20 | Wants more: one map, more planets or an expansion (9) | Beaten in 3–4 hours (4); laggy physics late game (3); progression ramps too fast mid-game |
| CRACK | 1 / 20 | Slow, off-putting start (2) | Upgrade costs outpace income; incremental mode ends abruptly and loses the base game's mystery; small UI clarity issues |
| Berry Bury Berry | 1 / 20 | The loop gets repetitive and pacing slows in the mid-to-late game (2) | Weak ending; janky; tagged idle despite having no automation |
| Can 'Em All | 1 / 20 | Wants co-op (3) and more content (3) | Prestige is pointless: every permanent upgrade can be bought in the first run, so there's no reason to replay (3) |
| No Asteroids | 0 / 20 | Repetitive core loop (2) | Progression speeds up so much the asteroid is erased early, then nothing to do (1); unclear upgrades; better with friends than solo |
| Playrooms | 0 / 20 | Wants more balls, rooms and chapters (3) | Jump scares too frequent for some (2; a cozy mode exists); no New Game+ |
| Selkie's Salvage&Co. | 0 / 20 | Almost no criticism; some upgrades feel worthless (1) | Wants more interaction with Selkie; no reward for clearing the whole ocean |

**Patterns across the hits:**

1. **Running out before the pile does.**
   - The most damaging complaint is when progression ends but the target is still far from done.
   - **Moon Sweepers:** about 99% of the moon left after everything is unlocked. This is the main reason it has the lowest rating of the 14 (82%).
   - **Quadrillion Carrots:** the reverse problem, a target that promised far more than the game holds.
   - **No Asteroids:** a milder version, where you finish so fast you're done early.
   - **The lesson:** the pile has to be sized to the upgrade curve. Too big and the late game is waiting; too small or oversold and players feel cheated.
2. **Upgrades that stop mattering.** Raised in 11 of 14 games:
   - New tools that make old ones obsolete (Potato Please, Quadrillion Carrots).
   - Prestige you can max in one run (Can 'Em All).
   - "+X%" filler nodes and illogical prices (SHRED, Lost Bitcoin).
   - Resets that wipe upgrades (Scale the Depths).
   - Upgrades that feel worthless (Selkie, Moon Sweepers).
   
   This matches the comparison games' complaint about upgrades running out or not being felt, so even hits get it.
3. **Short is mostly forgiven.**
   - Eight hits are called short (about 1–6 hours).
   - But the complaint is usually a wish for more, not an objection ("wants more planets"). It only turns into a value complaint at the top of the price range (Potato Please, $9.99).
   - One Million Coins, the shortest, is also the cheapest ($2.49).
4. **AI accusations are more common among hits than in the comparison set.**
   - Hits: 6 of 14 (strong in SHRED, Lost Bitcoin, Moon Sweepers; minor in One Million Coins, Potato Please, No Asteroids).
   - Comparison set: 4 of 20.
   - Visibility probably explains part of it: popular games attract more scrutiny and more skeptical reviewers.
5. **Bugs and performance matter less than among the comparison games.**
   - Serious performance problems appear mainly in the automation-heavy, physics-heavy late games (Moon Sweepers, Lost Bitcoin, SCRAPSCRAP).
   - Several hits have almost no bug complaints: Playrooms, Selkie, Can 'Em All, Berry Bury Berry.
   - Among the comparison games, bugs and performance came up in 12 of 20.
6. **The best-rated hits get almost no criticism except "more, please"** (Playrooms 98%, Selkie 99%, SCRAPSCRAP 97%, Berry Bury Berry 98%).

### The 20 comparison games at a glance

| Game | Reviews, % | Loop | Automation | Pressure | Length (reviewers) |
|---|---|---|---|---|---|
| Too Many Balls | 109, 69% | Collect sports balls across arenas → basket → sell | "Helpers" that some reviewers never saw | None | ~1.5 h |
| Hammer these nails! | 92, 85% | 10,000 nails: collect → place → hammer; paid per object | Auto pickup and placement skills | None | ~1.5–2 h |
| Beellionaire Incremental | 71, 69% | Hive frames → uncap → extract → 5,000,000 L jar | Drones, sprinklers, auto extractors, hoses; co-op | None | 4–10 h |
| PAYDIRT | 60, 75% | Mine ore off a conveyor → plinko settlement machine; pay off debt | None | Shifts, debt | 1–6 h |
| Billion Egg Farm | 50, 88% | Chickens lay eggs → belts and machines → ship; crossbreeding | Player-built physics conveyors | Night raids | ~5 h |
| Crypto in a Haystack | 48, 66% | Salvage heap → scan for wallets → furnace; two chapters | Hauling robots, drones, factory lines; co-op | Thieves, combat robots | 1–2 h |
| The Coast is Clear | 46, 84% | 11,625 beach items: collect and sort into bins and shops | Auto-sorter, hired dog; co-op | None | 9–17 h |
| FEED ME MORE BRAINS | 45, 97% | Throw brains into a god's mouth; orbs → skill tree each day | Cultists, portals, temple machinery | Day cycle | 6+ h |
| Space Numbers Go Up | 41, 73% | Shoot asteroids in rounds; walk the ship to upgrade | Turrets | Energy limits round length | 2–4 h |
| AMMO DUMP | 35, 80% | Shoot one cube, a bigger one drops; 30 cubes | Turrets, ammo machines | None | 1–2 h |
| At Once, My Lord! | 25, 80% | 10,000 body parts → recycling portals | None | None | 2–4 h |
| Just Kukuruza | 23, 52% | 1,000,000 corn ears → shell → bag → truck | Hired workers with jobs, conveyors | Wages | open-ended |
| GRASS.EXE | 21, 52% | Mow grass, find data cubes → restore folders | None | Viruses | 3–5 h |
| Island For Sale | 21, 95% | Pick up trash in the fog → cash machine; lantern fuel | None | Fuel leash; lose trash on pass-out | up to ~10 h |
| A Game About Picking Fruits | 21, 95% | Pick fruit, carry 5 → matching crates | None | None | 1.5–2 h |
| Bean in a Ball Pit | 20, 80% | Sink balls for cash; find 4–16 beans | Sweeper and hauler bots, cranes, conveyors | Best-time clock only | 10+ h (one estimate) |
| CYCLE01 | 17, 82% | Wash contaminated laundry to a rising daily quota | Extra washers and dryers | Quota, contamination damage | ~3 h |
| Grind Up | 16, 81% | Items from a machine → grinder; daily debt | None | Daily debt; fired if behind | ~40 min |
| Sea to Land | 16, 68% | Quarry and throw stone to turn 220,000 m² of sea into land | Construction crews; co-op | None | 4–5 h, unfinished |
| Just One More Coin | 11, 54% | Dig a dragon's coin hoard; find the key | Coin-o-Bot (passive income) | Stamina, encumbrance | ~3.4 h |

## Is the matrix a good idea?

**Yes, as a map.** It answers "which combinations exist, and which are empty", and that is what a designer looking for an angle needs. Two examples:

- A renewable-source game with player-built logistics exists only in Can 'Em All.
- A leash combined with a skill tree exists only in SCRAPSCRAP.

**No, as evidence of what works.** Three reasons:

1. **Every row is a hit.** All 14 have 1,600+ reviews. A feature present in most of them may just be present in most games, flops included. [Section 5](#5-hits-vs-low-review-games-of-the-same-format) adds 20 low-review games and finds that, once both sets come from the same kind of source, the hits are not clearly more complex. Only the tool ladder stands out, and only as a lead.
2. **14 rows can't separate 30 columns.** Any "median reviews with vs. without" split (in `feature_summary.csv`) swings on one or two games. Moon Sweepers alone moves most medians.
3. **Coverage is uneven.** Well-documented games pick up more blue cells simply because more was written about them. This likely inflates Lost Bitcoin and No Asteroids relative to Selkie's and One Million Coins.

The comparison in section 5 shows the third point is not a small one: with uneven sources, the hits seemed to have twice as many systems, and almost all of that gap disappeared on equal sources. Any further coding should use the same kind of source for every game.

---

## Sources

**SCRAPSCRAP**
- [GamerBlurb tips](https://gamerblurb.com/articles/scrapscrap-tips-best-upgrades-robots-and-abilities)
- [TreyexGaming walkthrough](https://www.treyexgaming.com/scrapscrap-walkthrough-guide/)
- [Tpose Gaming beginner guide](https://tposegaming.com/scrapscrap-beginner-guide/)

**Playrooms**
- [Whisper of the House guide](https://www.whisperofthehouse.com/playrooms)
- [walkthrough](https://www.whisperofthehouse.com/playrooms/walkthrough)
- [achievements](https://www.whisperofthehouse.com/playrooms/achievements)
- [Power Up Gaming](https://powerupgaming.co.uk/2026/11/07/what-is-playroom-inside-the-indie-horror-cleaning-game-taking-the-streaming-world-by-storm/)

**SHRED A BILLION**
- [dlcompare](https://www.dlcompare.com/gaming-news/shred-a-billion-guide-tools-upgrades-how-to-shred-faster-93164)
- [NeonLightsMedia](https://www.neonlightsmedia.com/blog/shred-a-billion-guide)
- [GamerBlurb](https://gamerblurb.com/articles/shred-a-billion-tips-and-tricks)

**Can 'Em All**
- [Whisper of the House](https://www.whisperofthehouse.com/can-em-all)
- [prestige & ending](https://www.whisperofthehouse.com/can-em-all/prestige-ending)
- [achievements](https://www.whisperofthehouse.com/can-em-all/achievements)
- [GamePretty 100% guide](https://gamepretty.com/can-em-all-100-guide-freedom-at-last-unlocked/)
- [GamerBlurb](https://gamerblurb.com/guides/can-em-all-tips)

**Quadrillion Carrots**
- [Whisper of the House](https://www.whisperofthehouse.com/quadrillion-carrots)
- [upgrades](https://www.whisperofthehouse.com/quadrillion-carrots/upgrades)
- [automation](https://www.whisperofthehouse.com/quadrillion-carrots/automation)
- [secrets](https://www.whisperofthehouse.com/quadrillion-carrots/secrets)
- [Tpose Gaming mandrakes](https://tposegaming.com/quadrillion-carrots-mandrake/)

**One Million Coins**
- [Grind & Strat strategy guide](https://grindnstrat.com/one-million-coins-strategy-guide/)
- Steam store page

**Berry Bury Berry**
- [berryburyberrywiki.com](https://www.berryburyberrywiki.com/)
- [Switchblade Gaming walkthrough](https://www.switchbladegaming.com/berry-bury-berry/complete-walkthrough/)
- [Rokykhan guide](https://www.rokykhan.com/2026/02/the-complete-guide-to-berry-bury-berry.html)
- berryburyberry.wiki was down (HTTP 521).

**Moon Sweepers**
- [KeenGamer walkthrough](https://www.keengamer.com/articles/guides/moon-sweepers-complete-walkthrough-tools-packager-automation/)
- [Whisper of the House](https://www.whisperofthehouse.com/moon-sweepers)
- [automation](https://www.whisperofthehouse.com/moon-sweepers/automation)
- [achievements](https://www.whisperofthehouse.com/moon-sweepers/achievements)
- [GamerBlurb all upgrades](https://gamerblurb.com/guides/moon-sweepers-all-upgrades)
- [Market Contracts](https://gamerblurb.com/guides/moon-sweepers-market-contracts-explained)

**Potato Please**
- [Whisper of the House](https://www.whisperofthehouse.com/potato-please)
- [automation](https://www.whisperofthehouse.com/potato-please/automation)
- [achievements](https://www.whisperofthehouse.com/potato-please/achievements)
- [GamerBlurb](https://gamerblurb.com/articles/potato-please-tips-and-tricks-beginners-guide)

**CRACK**
- [Whisper of the House](https://www.whisperofthehouse.com/crack)
- [Cloudspress guide](https://www.cloudspress.com/crack-egg-game-guide-controls-work-orders-puzzles-and-both-endings/)
- [games.gg first impressions](https://games.gg/news/crack-first-impressions/)
- [games.gg Incremental Mode guide](https://games.gg/crack/guides/crack-incremental-mode-guide-access-lab-upgrades-endless-play/)

**No Asteroids**
- [Whisper of the House](https://www.whisperofthehouse.com/no-asteroids)
- [upgrades](https://www.whisperofthehouse.com/no-asteroids/upgrades)
- [ship guns](https://www.whisperofthehouse.com/no-asteroids/ship-guns)
- [Prodigy Gamers beginner's guide](https://prodigygamers.com/2026/12/01/no-asteroids-beginners-guide-best-upgrades-tools-mineral-prices-ship-guns/)

**Scale the Depths**
- [community wiki](https://scale-the-depths.pages.dev/)
- [IG News review](https://news.instant-gaming.com/en/articles/22653-scale-of-the-depths-review-some-great-fun-with-a-few-rough-edges)

**Selkie's Salvage&Co.**
- Steam store page
- [Bug Quest](https://bugquest.substack.com/p/selkies-salvage-and-co)
- [IndieForGames](https://indieforgames.com/games/selkies-salvage-co/)

**Lost Bitcoin**
- [Whisper of the House](https://www.whisperofthehouse.com/lost-bitcoin)
- [upgrades](https://www.whisperofthehouse.com/lost-bitcoin/upgrades)
- [factory](https://www.whisperofthehouse.com/lost-bitcoin/factory)
- [Grind & Strat upgrades guide](https://grindnstrat.com/lost-bitcoin-upgrades-guide/)
- [wikily.gg](https://wikily.gg/lost-bitcoin/upgrades)

**Couldn't be read (HTTP 403):**
- Destructoid's pages on Moon Sweepers, No Asteroids and Potato Please
- Dot Esports on CRACK 2.0

**Hits' review criticism (section 5).** Top-rated and most-recent English reviews on Steam Community, read 2026-12-16, 20 per game:
- SCRAPSCRAP: [top rated](https://steamcommunity.com/app/5279840/reviews/?browsefilter=toprated&filterLanguage=english), [most recent](https://steamcommunity.com/app/5279840/reviews/?browsefilter=mostrecent&filterLanguage=english)
- Playrooms: [top rated](https://steamcommunity.com/app/5037510/reviews/?browsefilter=toprated&filterLanguage=english), [most recent](https://steamcommunity.com/app/5037510/reviews/?browsefilter=mostrecent&filterLanguage=english)
- SHRED A BILLION: [top rated](https://steamcommunity.com/app/5472080/reviews/?browsefilter=toprated&filterLanguage=english), [most recent](https://steamcommunity.com/app/5472080/reviews/?browsefilter=mostrecent&filterLanguage=english)
- Can 'Em All: [top rated](https://steamcommunity.com/app/5133900/reviews/?browsefilter=toprated&filterLanguage=english), [most recent](https://steamcommunity.com/app/5133900/reviews/?browsefilter=mostrecent&filterLanguage=english)
- Quadrillion Carrots: [top rated](https://steamcommunity.com/app/5152560/reviews/?browsefilter=toprated&filterLanguage=english), [most recent](https://steamcommunity.com/app/5152560/reviews/?browsefilter=mostrecent&filterLanguage=english)
- One Million Coins: [top rated](https://steamcommunity.com/app/5258340/reviews/?browsefilter=toprated&filterLanguage=english), [most recent](https://steamcommunity.com/app/5258340/reviews/?browsefilter=mostrecent&filterLanguage=english)
- Berry Bury Berry: [top rated](https://steamcommunity.com/app/3370870/reviews/?browsefilter=toprated&filterLanguage=english), [most recent](https://steamcommunity.com/app/3370870/reviews/?browsefilter=mostrecent&filterLanguage=english)
- Moon Sweepers: [top rated](https://steamcommunity.com/app/5335510/reviews/?browsefilter=toprated&filterLanguage=english), [most recent](https://steamcommunity.com/app/5335510/reviews/?browsefilter=mostrecent&filterLanguage=english)
- Potato Please: [top rated](https://steamcommunity.com/app/5266240/reviews/?browsefilter=toprated&filterLanguage=english), [most recent](https://steamcommunity.com/app/5266240/reviews/?browsefilter=mostrecent&filterLanguage=english)
- CRACK: [top rated](https://steamcommunity.com/app/4312190/reviews/?browsefilter=toprated&filterLanguage=english), [most recent](https://steamcommunity.com/app/4312190/reviews/?browsefilter=mostrecent&filterLanguage=english)
- No Asteroids: [top rated](https://steamcommunity.com/app/5527800/reviews/?browsefilter=toprated&filterLanguage=english), [most recent](https://steamcommunity.com/app/5527800/reviews/?browsefilter=mostrecent&filterLanguage=english)
- Scale the Depths: [top rated](https://steamcommunity.com/app/3198890/reviews/?browsefilter=toprated&filterLanguage=english), [most recent](https://steamcommunity.com/app/3198890/reviews/?browsefilter=mostrecent&filterLanguage=english)
- Selkie's Salvage&Co.: [top rated](https://steamcommunity.com/app/4984870/reviews/?browsefilter=toprated&filterLanguage=english), [most recent](https://steamcommunity.com/app/4984870/reviews/?browsefilter=mostrecent&filterLanguage=english)
- Lost Bitcoin: [top rated](https://steamcommunity.com/app/5427110/reviews/?browsefilter=toprated&filterLanguage=english), [most recent](https://steamcommunity.com/app/5427110/reviews/?browsefilter=mostrecent&filterLanguage=english)

**Comparison set (section 5).** Each game's Steam store page text (from the project database) and its top-rated English reviews on Steam Community, read 2026-12-16:
- [A Game About Picking Fruits](https://steamcommunity.com/app/5243280/reviews/?browsefilter=toprated&filterLanguage=english)
- [AMMO DUMP](https://steamcommunity.com/app/5487150/reviews/?browsefilter=toprated&filterLanguage=english)
- [At Once, My Lord!](https://steamcommunity.com/app/5100770/reviews/?browsefilter=toprated&filterLanguage=english)
- [Bean in a Ball Pit](https://steamcommunity.com/app/5353510/reviews/?browsefilter=toprated&filterLanguage=english)
- [Beellionaire Incremental: Bee Simulator](https://steamcommunity.com/app/4970630/reviews/?browsefilter=toprated&filterLanguage=english)
- [Billion Egg Farm](https://steamcommunity.com/app/4610360/reviews/?browsefilter=toprated&filterLanguage=english)
- [CYCLE01](https://steamcommunity.com/app/4782770/reviews/?browsefilter=toprated&filterLanguage=english)
- [Crypto in a Haystack](https://steamcommunity.com/app/5330680/reviews/?browsefilter=toprated&filterLanguage=english)
- [FEED ME MORE BRAINS](https://steamcommunity.com/app/4553100/reviews/?browsefilter=toprated&filterLanguage=english)
- [GRASS.EXE](https://steamcommunity.com/app/5459380/reviews/?browsefilter=toprated&filterLanguage=english)
- [Grind Up](https://steamcommunity.com/app/4597620/reviews/?browsefilter=toprated&filterLanguage=english)
- [Hammer these nails!](https://steamcommunity.com/app/5229450/reviews/?browsefilter=toprated&filterLanguage=english)
- [Island For Sale](https://steamcommunity.com/app/4286960/reviews/?browsefilter=toprated&filterLanguage=english)
- [Just Kukuruza](https://steamcommunity.com/app/5306810/reviews/?browsefilter=toprated&filterLanguage=english)
- [Just One More Coin](https://steamcommunity.com/app/5233670/reviews/?browsefilter=toprated&filterLanguage=english)
- [PAYDIRT](https://steamcommunity.com/app/5074300/reviews/?browsefilter=toprated&filterLanguage=english)
- [Sea to Land](https://steamcommunity.com/app/5457690/reviews/?browsefilter=toprated&filterLanguage=english)
- [Space Numbers Go Up](https://steamcommunity.com/app/4364650/reviews/?browsefilter=toprated&filterLanguage=english)
- [The Coast is Clear: Tidy up the Beach!](https://steamcommunity.com/app/5205300/reviews/?browsefilter=toprated&filterLanguage=english)
- [Too Many Balls](https://steamcommunity.com/app/4627590/reviews/?browsefilter=toprated&filterLanguage=english)
