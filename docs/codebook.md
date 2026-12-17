# Labeling codebook

There are two layers of labels. **Layer A** is computed from Steam user tags for every game.
**Layer B** is assigned by hand (by Claude) from each game's name, short description, top tags
and header image, and stored in `labels/labels.csv`.

---

## Layer A: tag-based features (every game)

Source: Steam user tags from `IStoreBrowseService/GetItems`. Each game has up to 20 tags,
each with a weight that reflects how many players applied it. A tag's **share** is its weight
divided by the total weight of that game's 20 tags.

For each group below:

* `<group>_score` is the sum of the shares of the group's tags (0 = none; typically 0–0.25).
* `<group>_flag` is 1 if any of the group's tags is among the game's top 20.

| Feature | Tags |
|---|---|
| `tone_humor` | Funny, Comedy, Memes, Dark Humor, Satire |
| `tone_surreal` | Surreal, Psychedelic, Abstract, Experimental, Lovecraftian |
| `tone_cozy` | Cozy, Wholesome, Cute, Family Friendly |
| `tone_dark` | Dark, Horror, Psychological Horror, Survival Horror, Gore, Violent, Dark Fantasy |
| `tone_story` | Story Rich, Emotional, Choices Matter, Multiple Endings |
| `tone_adult` | Sexual Content, Nudity, Hentai |
| `art_pixel` | Pixel Graphics |
| `art_anime` | Anime |
| `art_cartoon` | Cartoony, Cartoon |
| `art_handdrawn` | Hand-drawn, Comic Book |
| `art_minimalist` | Minimalist |
| `art_3d` | 3D |
| `art_realistic` | Realistic |
| `art_stylized` | Stylized |
| `art_text` | Text-Based, Interactive Fiction |

"Relaxing" is left out of `tone_cozy` on purpose: it appears on 45% of games and works as a
genre tag for idlers rather than a tone.

---

## Layer B: manual labels

One row per game in `labels/labels.csv`.

**Sample (stratified, 4,071 games).** Hits are rare (7.8% of games old enough to judge), so a
plain random sample would contain too few successful games to compare themes. The sample therefore has two strata:

| Stratum | Who is in it | Games | Sampled |
|---|---|---|---|
| `50plus` | every game with 50+ reviews (includes every hit and breakout) | 2,561 | all |
| `under50` | games with fewer than 50 reviews that fall in a random 2,000 drawn from all 9,955 games (seed 42) | 7,394 | 1,510 |

Sample games are served for labeling in a fixed random order (seed 43), so at any point
the labeled games are a random sample *within each stratum*. Every estimate that describes the
whole market (game counts, hit rates, supply shares) weights each labeled game by
`games in its stratum / labeled games in its stratum`. Once labeling is complete that is
1.0 for `50plus` games and about 4.9 for `under50` games (`steaminc.labeling.stratum_weights`).

### `theme`: the primary subject or setting (pick one)

| Value | Definition | Examples of the kind of game |
|---|---|---|
| `fantasy` | Swords, magic, dungeons, heroes, dragons, RPG worlds | clicker RPGs, dungeon idlers |
| `scifi_space` | Spaceships, robots, aliens, colonies, futuristic tech | space-mining idlers |
| `cosmic_science` | Evolution, physics, biology, the universe as a progression | cell-to-civilization games |
| `business_money` | Companies, money, stocks, factories, capitalism as the fantasy | tycoon / capitalist idlers |
| `everyday_life` | Jobs, school, home, cities, ordinary modern life | office or city idlers |
| `nature_animals` | Animals, pets, plants, farming, fishing, gardens | cat, fish or garden idlers |
| `food_cooking` | Food, restaurants, baking, cooking | cookie or restaurant idlers |
| `horror_occult` | Monsters, demons, cults, the macabre as the subject | eldritch idlers |
| `history_myth` | Real history, ancient civilizations, mythology, gods | Roman or Norse idlers |
| `internet_meme` | Memes, internet culture, streamers, gaming in-jokes as the subject | meme clickers |
| `fanservice` | Attractive characters or sexual content is the main draw | anime-girl clickers |
| `abstract` | No representational subject: numbers, shapes, particles, pure UI | number-go-up games |
| `other` | Clear subject that fits none of the above (sports, music, vehicles…) | |

When two themes fit, pick the one the **store page leads with** (name, first sentence of the
description, header image).

### `tone`: the emotional register (pick one)

| Value | Definition |
|---|---|
| `humorous` | Jokes, parody, absurd comedy or meme humor are central to the pitch |
| `surreal` | Dreamlike, weird, uncanny or psychedelic; strangeness is the hook, played straight or not |
| `cozy` | Warm, cute, gentle, wholesome; low tension |
| `dark` | Grim, horror, melancholic, violent or unsettling |
| `earnest` | Played straight: epic, adventurous, heroic, scientific or competitive, with no particular comedy or warmth |
| `neutral` | No discernible tone: a purely mechanical or minimal pitch |

Upbeat but not joking: a bright cartoon tycoon with no actual jokes is `neutral`, not `humorous`.
`humorous` needs comedy in the pitch itself (jokes, puns, parody, absurd premise played for laughs).

Humor vs. surreal: if the weirdness is there **for laughs**, it's `humorous`. If it's there
**for mood or mystery**, it's `surreal`.

### `art_style`: from the header image (pick one)

| Value | Definition |
|---|---|
| `pixel` | Visible pixel art |
| `cartoon_2d` | Clean vector or cartoon 2D illustration |
| `anime` | Anime or manga character art |
| `painterly` | Hand-drawn, painted or sketchy illustration with visible texture |
| `3d` | 3D-rendered models (stylized or low-poly included) |
| `realistic` | Photographic or realistic rendering |
| `minimalist_ui` | Flat shapes, text, numbers or UI elements with little or no illustration |
| `mixed_other` | None of the above, or no clear dominant style |

### Other fields

| Field | Values | Definition |
|---|---|---|
| `genre_fit` | core / partial / none | `core`: the incremental, idle or clicker loop is the main game. `partial`: another genre (auto-battler, management, MMO, roguelite…) with significant incremental progression. `none`: the tag is misapplied (jigsaws, visual novels, action games that only carry the tag). Many games tag "Incremental" or "Idler" to ride the genre's popularity. |
| `steam_item_farm` | 0/1 | 1 if a main hook is earning Steam inventory items or tradable drops (Banana-style). Review counts for these games reflect item farming, not play. |
| `text_based` | 0/1 | 1 if the game is mainly played through text, numbers and buttons, with little illustrated content (judged from description and tags; a game can have a fancy header and still be text-based) |
| `desktop_idler` | 0/1 | 1 if it runs on the desktop or taskbar alongside other apps (desktop companion, taskbar or overlay idler) |
| `fanservice` | 0/1 | 1 if sexualized characters or sexual content are a primary selling point (independent of theme) |
| `confidence` | high / medium / low | How sure the labeler is about `theme` and `tone` |
| `note` | free text | Short reason for any non-obvious call |

### Rules

* Judge the game as **marketed**, from its store information. Don't use outside knowledge of how well it did.
* The text is not translated. If the description isn't in English, label from the tags and image and set `confidence=low`.
* Label the game, not the franchise. A licensed game takes its theme from what it's about.
