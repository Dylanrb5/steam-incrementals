"""Mechanics of 2026 3D incremental games: what the store pages promise, how far players get.

Population: every hand-labeled core/partial 3D game released in 2026 (all with 50+ reviews,
plus the random sample under 50). Comparing winners with weaker games in the same lane is
the only way to ask whether a mechanic goes with success; the top 30 alone cannot answer it.

Sources (both free, no key):
* Store page (already cached by `details`): description text, categories (co-op, controller,
  cloud), achievement count, screenshots and trailers.
* ISteamUserStats/GetGlobalAchievementPercentagesForApp: the share of players who unlocked each
  achievement. The rarest achievement and any "ending" achievement show how far players get.

Mechanic flags are keyword matches on the store description: they record what the developer
*advertises*, not how well it is built. Player playtime and review text (the natural sources
for completion time and upgrade-quality complaints) are unavailable: store/appreviews has
redirected to the store homepage since 2026-12-14.

Outputs: per-game table, feature prevalence by review group, one-at-a-time review models,
a joint model (polish vs complexity) and the advertised-systems vs rating correlation.

    python -m steaminc mechanics
"""
from __future__ import annotations

import html
import json
import re
import warnings
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm

from .analysis import BLUE, GRAY, INK, MUTED, ORANGE, _style, wmean, wmedian
from .deepdive_3d import OUT as DD_OUT, _frame
from .fetch import CachedFetcher

OUT = DD_OUT / "mechanics"
ACH_URL = "https://api.steampowered.com/ISteamUserStats/GetGlobalAchievementPercentagesForApp/v2/"

# Keyword patterns (case-insensitive) on the store description. Kept deliberately literal.
FLAGS = {
    "skill_tree": r"skill[- ]?tree|talent tree|tech tree|upgrade tree|research tree",
    "prestige": r"prestige|rebirth|reincarnat|ascen(d|sion)|new game\+|reset (your|for|to)|soft reset",
    "automation": r"automat|drone|robot|worker|minion|helper|employee|auto[- ]?(collect|click|mine|sell)|turret|idle while",
    "coop_text": r"\bco-?op|multiplayer|with friends|play together",  # \b: not "scoop"
    "collectibles": r"collectib|secret|hidden|easter egg|relic|artifact",
    "finite_ending": r"\bending\b|final boss|the end\b|finale|beat the game|complete the game|credits|escape|what'?s behind|\bfinish\b",
    "zones": r"\b(levels?|zones?|biomes?|areas?|worlds?|floors?|planets?|islands?|layers?|depths?)\b",
    "physics": r"physics|ragdoll|destruct|smash|crush|shred|explod",
    "first_person": r"first[- ]person|fps\b",
    "tools": r"\btools?\b|shovel|vacuum|hammer|pickaxe|drill|weapon|gun|laser",
    "boss_or_combat": r"\bboss|enem(y|ies)|combat|fight|battle",
    "story": r"\bstory|narrative|lore|characters?\b|dialogue",
    "humor_text": r"funny|hilarious|absurd|silly|ridiculous|stupid|chaos|chaotic",
    "short_promise": r"short|bite-?sized|an? (afternoon|evening)|couple of hours|few hours",
    "content_volume": r"hours of|endless|infinite|forever|never[- ]ending|hundreds of",
    # A single finite thing to clear (a pile, a vault, a Moon). Rough: catches about two-thirds
    # of the hand-coded "pile" games in the top 30.
    "finite_target": r"exactly|every last|finite|one million|a billion|pile|mountain|haystack|vault|clean (it|up|the)"
                     r"|clear (the|every|it)|the whole \w+|covered in|all \d[\d,]* ",
}
NUM_UPGRADES = re.compile(r"(\d[\d,]*)\+?\s*(?:different |unique |powerful |meaningful )?(?:upgrades|skills|perks|nodes|abilities|proficienc)", re.I)
NUM_HOURS = re.compile(r"(\d+)\s*(?:-|–|to)?\s*(\d+)?\+?\s*hours?", re.I)
END_ACH = re.compile(r"end|final|finish|complete|beat|escape|credits|win|victory|ascen|prestige|last|all_|100", re.I)


def _text(appid: int) -> tuple[str, dict]:
    raw = CachedFetcher("appdetails").load(appid)
    d = raw.get(str(appid), raw)
    d = d.get("data", d)
    txt = html.unescape(re.sub(r"<[^>]+>", " ", d.get("detailed_description") or d.get("about_the_game") or ""))
    return re.sub(r"\s+", " ", txt).strip(), d


def store_features(appid: int) -> dict:
    txt, d = _text(appid)
    cats = {c["description"] for c in d.get("categories", [])}
    f = {k: int(bool(re.search(p, txt, re.I))) for k, p in FLAGS.items()}
    ups = [int(n.replace(",", "")) for n in NUM_UPGRADES.findall(txt) if n.replace(",", "").isdigit()]
    hours = [int(h) for m in NUM_HOURS.findall(txt) for h in m if h]
    f.update({
        "desc_words": len(txt.split()),
        "stated_upgrades": max(ups) if ups else np.nan,
        "stated_hours": min(hours) if hours else np.nan,
        "coop": int(bool(cats & {"Online Co-op", "Co-op", "LAN Co-op", "Shared/Split Screen Co-op"}) or f["coop_text"]),
        "controller": int(bool(cats & {"Full controller support", "Partial Controller Support"})),
        "cloud": int("Steam Cloud" in cats),
        "n_achievements_store": (d.get("achievements") or {}).get("total", 0),
        "n_screenshots": len(d.get("screenshots") or []),
        "n_trailers": len(d.get("movies") or []),
        "has_dlc": int(bool(d.get("dlc"))),
    })
    f["n_mechanic_flags"] = sum(f[k] for k in ["skill_tree", "prestige", "automation", "coop", "collectibles",
                                                 "finite_ending", "zones", "tools", "boss_or_combat", "story"])
    return f


def achievement_features(fetcher: CachedFetcher, appid: int, n_store: int) -> dict:
    if not n_store:
        return {"n_achievements": 0}
    if fetcher.has(appid):
        data = fetcher.load(appid)
    else:
        # Steam answers 403 for apps without public achievement stats; cache that as empty
        # instead of retrying with backoff.
        fetcher._wait_turn()
        r = fetcher.session.get(ACH_URL, params={"gameid": appid}, timeout=60)
        data = r.json() if r.status_code == 200 else {"status": r.status_code}
        if r.status_code in (200, 403, 404):
            fetcher.save(appid, data)
    ach = (data.get("achievementpercentages") or {}).get("achievements") or []
    if not ach:
        return {"n_achievements": 0}
    df = pd.DataFrame(ach)
    df["percent"] = pd.to_numeric(df["percent"], errors="coerce")
    end = df[df["name"].str.contains(END_ACH)]
    return {"n_achievements": len(df),
            "ach_median_pct": df["percent"].median(),
            "ach_rarest_pct": df["percent"].min(),
            "ach_share_under_10": (df["percent"] < 10).mean(),
            "ach_end_named": ",".join(end.sort_values("percent")["name"].head(3)),
            "ach_end_pct": end["percent"].min() if len(end) else np.nan}


def build_table() -> pd.DataFrame:
    g = _frame()
    a = g[g["is_3d"] == 1].copy()
    fetcher = CachedFetcher("achievements")
    rows = []
    for i, r in enumerate(a.itertuples(), 1):
        sf = store_features(r.appid)
        rows.append({"appid": r.appid, **sf, **achievement_features(fetcher, r.appid, sf["n_achievements_store"])})
        if i % 25 == 0:
            print(f"  {i}/{len(a)} games")
    f = pd.DataFrame(rows)
    keep = ["appid", "name", "release_date", "month", "total_reviews", "log_reviews", "pct_positive", "price_usd",
            "is_free", "price_band", "has_demo", "n_languages", "genre_fit", "theme", "tone", "tier", "weight",
            "stratum", "paid_for_its_month", "hit", "breakout", "age_days"]
    t = a[keep].merge(f, on="appid")
    t["group"] = np.select([t["total_reviews"] >= 500, t["total_reviews"] >= 50], ["500+", "50-499"], "under 50")
    t["rank"] = t["total_reviews"].rank(ascending=False, method="first").astype(int)
    return t.sort_values("total_reviews", ascending=False)


FEATURES = ["skill_tree", "prestige", "automation", "coop", "collectibles", "finite_ending", "zones", "physics",
            "first_person", "tools", "boss_or_combat", "story", "humor_text", "short_promise", "content_volume",
            "finite_target", "controller", "cloud", "has_dlc", "has_demo"]
# Pre-chosen feature combinations (chosen from earlier findings before looking at the data;
# not a search over all pairs). Each is tested as an interaction in the month+price model.
# Hand codes for the four combination features, all 186 games, read blind to reviews and
# names from store text. Stricter than the keyword flags: a tool ladder needs named tools
# that replace each other, a finite target is a countable stock or area the game is about
# clearing or filling, automation is helpers or machines doing the main work, co-op as
# Steam lists it.
HAND_CODES = Path(__file__).resolve().parent.parent / "labels" / "mechanics_3d_combo_handcodes.csv"
COMBOS = [("finite_target", "tools"), ("coop", "finite_target"), ("automation", "finite_target")]
# Joint model: polish and reach signals against complexity signals, all at once.
JOINT = ["coop", "controller", "n_mechanic_flags", "prestige", "skill_tree", "automation", "finite_target"]
NUMERIC = ["desc_words", "stated_upgrades", "n_mechanic_flags", "n_achievements", "ach_median_pct", "ach_rarest_pct",
           "ach_share_under_10", "ach_end_pct", "n_screenshots", "n_trailers", "pct_positive", "price_usd", "n_languages"]


def _controls(t: pd.DataFrame) -> pd.DataFrame:
    """Release-month and price-band dummies shared by every review model."""
    base = pd.get_dummies(t["month"].astype(int), prefix="m", drop_first=True, dtype=float)
    for lvl in ["free", "5_to_10", "10_to_20", "20_plus"]:
        base[f"price_{lvl}"] = (t["price_band"] == lvl).astype(float)
    return base


def joint_model(t: pd.DataFrame) -> pd.DataFrame:
    """All JOINT features in one month- and price-adjusted model, to see which survive together."""
    X = sm.add_constant(_controls(t).join(t[JOINT].astype(float)))
    X = X.loc[:, X.std() > 0].assign(const=1.0)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        res = sm.WLS(t["log_reviews"], X, weights=t["weight"]).fit(cov_type="HC1")
    ci = res.conf_int()
    return pd.DataFrame({"feature": JOINT, "review_multiplier": np.exp(res.params[JOINT]).values,
                         "lo": np.exp(ci.loc[JOINT, 0]).values, "hi": np.exp(ci.loc[JOINT, 1]).values,
                         "p": res.pvalues[JOINT].values, "n": int(res.nobs)})


def with_hand_codes(t: pd.DataFrame) -> pd.DataFrame:
    """The table with finite_target, tools, automation and coop replaced by the hand codes."""
    h = pd.read_csv(HAND_CODES).rename(columns={"tool_ladder": "tools"}).drop(columns="name")
    out = t.drop(columns=["finite_target", "tools", "automation", "coop"]).merge(h, on="appid", how="left")
    assert out[["finite_target", "tools", "automation", "coop"]].notna().all().all(), "hand codes missing for some games"
    return out


def singles(t: pd.DataFrame, feats=("finite_target", "tools", "automation", "coop")) -> pd.DataFrame:
    """Each feature alone, same month+price model: reviews multiplier and 95% CI."""
    base = _controls(t)
    rows = []
    for f in feats:
        X = sm.add_constant(base.join(t[f].astype(float).rename("f")))
        X = X.loc[:, X.std() > 0].assign(const=1.0)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            res = sm.WLS(t["log_reviews"], X, weights=t["weight"]).fit(cov_type="HC1")
        lo, hi = np.exp(res.conf_int().loc["f"])
        rows.append({"feature": f, "share": wmean(t[f].astype(float), t["weight"]), "mult": np.exp(res.params["f"]),
                     "lo": lo, "hi": hi, "p": res.pvalues["f"]})
    return pd.DataFrame(rows)


def combos(t: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """For each pair (a, b): log reviews ~ a + b + a*b + month + price band (WLS, HC1).

    The interaction multiplier is how much more (or less) the pair gives than the two
    features' separate effects multiplied together; 1.0 means they simply add up.
    Also returns the 2x2 cells: games, games with 500+ reviews, weighted median reviews."""
    base = _controls(t)
    models, cells = [], []
    for a, b in COMBOS:
        x = pd.DataFrame({"a": t[a].astype(float), "b": t[b].astype(float)})
        x["ab"] = x["a"] * x["b"]
        X = sm.add_constant(base.join(x))
        X = X.loc[:, X.std() > 0].assign(const=1.0)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            res = sm.WLS(t["log_reviews"], X, weights=t["weight"]).fit(cov_type="HC1")
        ci = res.conf_int()
        row = {"combo": f"{a} x {b}", "n": int(res.nobs)}
        for term, label in (("a", a), ("b", b), ("ab", "interaction")):
            row[f"{label}_mult"] = np.exp(res.params[term])
            row[f"{label}_lo"], row[f"{label}_hi"] = np.exp(ci.loc[term, 0]), np.exp(ci.loc[term, 1])
            row[f"{label}_p"] = res.pvalues[term]
        # Both features vs neither, adding up all three terms.
        both = res.params[["a", "b", "ab"]].sum()
        var = res.cov_params().loc[["a", "b", "ab"], ["a", "b", "ab"]].to_numpy().sum()
        row["both_vs_neither_mult"] = np.exp(both)
        row["both_vs_neither_lo"], row["both_vs_neither_hi"] = np.exp(both - 1.96 * var ** 0.5), np.exp(both + 1.96 * var ** 0.5)
        models.append(row)
        for va in (0, 1):
            for vb in (0, 1):
                c = t[(t[a] == va) & (t[b] == vb)]
                cells.append({"combo": f"{a} x {b}", a: va, b: vb, "games": len(c), "games_500plus": int((c["total_reviews"] >= 500).sum()),
                              "weighted_median_reviews": wmedian(c["total_reviews"], c["weight"]) if len(c) else np.nan,
                              "weighted_share_500plus": wmean((c["total_reviews"] >= 500).astype(float), c["weight"]) if len(c) else np.nan})
    return pd.DataFrame(models), pd.DataFrame(cells)


def rating_vs_systems(t: pd.DataFrame) -> dict:
    """Do games that advertise more systems get rated worse? Games with 50+ reviews, unweighted."""
    s = t[t["total_reviews"] >= 50]
    return {"n": len(s), "spearman_rho": round(float(s["n_mechanic_flags"].corr(s["pct_positive"], method="spearman")), 3)}


def compare(t: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Prevalence of each feature by outcome group, and its month-adjusted link to reviews."""
    rows = []
    for col in FEATURES + NUMERIC:
        row = {"feature": col}
        for grp, s in t.groupby("group"):
            x = s[col].astype(float)
            ok = x.notna()
            row[f"{grp}"] = wmean(x[ok], s.loc[ok, "weight"]) if col in FEATURES else wmedian(x[ok], s.loc[ok, "weight"])
            row[f"{grp}_n"] = int(ok.sum())
        rows.append(row)
    prevalence = pd.DataFrame(rows)

    # One feature at a time: log(1+reviews) ~ feature + release month + price band (WLS, HC1).
    base = _controls(t)
    eff = []
    for col in FEATURES + ["n_mechanic_flags", "desc_words", "stated_upgrades", "n_achievements", "ach_rarest_pct"]:
        x = t[col].astype(float)
        if col in ("desc_words", "stated_upgrades", "n_achievements"):
            x = np.log1p(x)
        ok = x.notna()
        if ok.sum() < 20 or x[ok].std() == 0:
            continue
        X = sm.add_constant(base[ok].assign(feature=x[ok]))
        X = X.loc[:, X.std() > 0].assign(const=1.0)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            res = sm.WLS(t.loc[ok, "log_reviews"], X, weights=t.loc[ok, "weight"]).fit(cov_type="HC1")
        ci = res.conf_int().loc["feature"]
        eff.append({"feature": col, "n": int(ok.sum()), "scale": "log1p" if col in ("desc_words", "stated_upgrades", "n_achievements") else "raw",
                    "review_multiplier": np.exp(res.params["feature"]), "lo": np.exp(ci[0]), "hi": np.exp(ci[1]),
                    "p": res.pvalues["feature"]})
    return prevalence, pd.DataFrame(eff).sort_values("p")


def _figure(t: pd.DataFrame) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.3))
    colors = {"500+": BLUE, "50-499": ORANGE, "under 50": GRAY}
    for grp, s in t.groupby("group"):
        axes[0].scatter(s["n_mechanic_flags"] + np.random.default_rng(1).uniform(-0.15, 0.15, len(s)),
                        s["total_reviews"].clip(lower=1), s=18, color=colors[grp], alpha=0.75, label=grp)
        ok = s["ach_rarest_pct"].notna()
        axes[1].scatter(s.loc[ok, "n_achievements"], s.loc[ok, "ach_rarest_pct"], s=18, color=colors[grp], alpha=0.75, label=grp)
    axes[0].set_yscale("log")
    axes[0].set_xlabel("Advertised mechanics (count of 10 keyword flags)")
    axes[0].set_ylabel("Steam reviews (log scale)")
    axes[0].set_title("More advertised systems, more reviews?", loc="left", color=INK, fontsize=11)
    axes[1].set_xscale("symlog")
    axes[1].set_xlabel("Achievements")
    axes[1].set_ylabel("Rarest achievement, % of players")
    axes[1].set_title("How far players get", loc="left", color=INK, fontsize=11)
    for ax in axes:
        _style(ax)
        ax.legend(frameon=False, fontsize=8, title="reviews", title_fontsize=8)
    fig.text(0.01, 0.01, "2026 3D incremental games (hand-labeled). Mechanics are keyword flags on store descriptions.",
             color=MUTED, fontsize=7.5)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(OUT / "mechanics_vs_reviews.png", dpi=150)
    plt.close(fig)


def run_mechanics() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    t = build_table()
    t.drop(columns=["weight", "stratum"]).round(3).to_csv(OUT / "games_3d_2026_mechanics.csv", index=False)
    prev, eff = compare(t)
    prev.round(3).to_csv(OUT / "feature_by_group.csv", index=False)
    eff.round(4).to_csv(OUT / "feature_effects.csv", index=False)
    joint = joint_model(t)
    joint.round(4).to_csv(OUT / "joint_model.csv", index=False)
    combo_models, combo_cells = combos(t)
    combo_models.round(4).to_csv(OUT / "combo_models.csv", index=False)
    combo_cells.round(3).to_csv(OUT / "combo_cells.csv", index=False)
    th = with_hand_codes(t)
    hand_single = singles(th)
    hand_single.round(4).to_csv(OUT / "hand_single_effects.csv", index=False)
    hand_joint = joint_model(th)
    hand_joint.round(4).to_csv(OUT / "joint_model_hand.csv", index=False)
    hand_models, hand_cells = combos(th)
    hand_models.round(4).to_csv(OUT / "combo_models_hand.csv", index=False)
    hand_cells.round(3).to_csv(OUT / "combo_cells_hand.csv", index=False)
    rating = rating_vs_systems(t)
    (OUT / "rating_vs_systems.json").write_text(json.dumps(rating, indent=2))
    _figure(t)
    pd.set_option("display.width", 220)
    print(t.groupby("group").size())
    print(prev.round(3).to_string())
    print(eff.round(3).to_string())
    print("Joint model:\n" + joint.round(3).to_string(index=False))
    print("Combinations:\n" + combo_models.round(3).T.to_string())
    print(combo_cells.round(3).to_string(index=False))
    print("Hand codes, single:\n" + hand_single.round(3).to_string(index=False))
    print("Hand codes, joint:\n" + hand_joint.round(3).to_string(index=False))
    print("Hand codes, combinations:\n" + hand_models.round(3).T.to_string())
    print(hand_cells.round(3).to_string(index=False))
    print(f"Advertised systems vs % positive (50+ reviews): Spearman {rating['spearman_rho']} (n = {rating['n']})")
    cols = ["rank", "name", "total_reviews", "pct_positive", "price_usd", "desc_words", "stated_upgrades", "stated_hours",
            "n_mechanic_flags", "skill_tree", "prestige", "automation", "coop", "collectibles", "finite_ending",
            "n_achievements", "ach_median_pct", "ach_rarest_pct", "ach_end_named", "ach_end_pct"]
    print(t[cols].head(30).round(1).to_string())
