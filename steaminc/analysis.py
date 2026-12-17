"""Phase 3: what predicts success, and which themes and tones are undersupplied.

Population. Hand-labeled games whose genre_fit is "core" or "partial" (real incremental,
idle or clicker games, not the visual novels and puzzle games that carry the tags).
Outcome models use only games released at least 182 days before the snapshot.

Weights. Every game with 50+ reviews is labeled; games under 50 reviews are a random
sample. Each labeled game carries weight (games in its stratum) / (labeled games in its
stratum), so weighted figures describe all tagged games, not the over-sampled popular ones.
Standard errors are heteroskedasticity-robust (HC1) and intervals for rates come from a
bootstrap that resamples within each stratum.

Outputs go to output/ (CSV tables) and output/figures/ (PNG charts); output/results.json
holds the headline numbers the report quotes.

    python -m steaminc analyze
"""
from __future__ import annotations

import json
import sqlite3
import warnings

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import optimize, special, stats

from .config import DB_PATH, OUTPUT
from .labeling import labeling_order, load_labels, stratum_weights

FIG = OUTPUT / "figures"
RNG_SEED = 7
N_BOOT = 1000
SMALL_CELL = 5            # grid cells with fewer labeled games are flagged, not ranked
RECENT_DAYS = 730         # "recent supply" = releases in the two years before the snapshot
DEFINING_TAGS = {"Incremental", "Idler", "Clicker"}

TONES = ["humorous", "surreal", "cozy", "dark", "earnest", "neutral"]
THEMES = ["fantasy", "scifi_space", "cosmic_science", "business_money", "everyday_life",
          "nature_animals", "food_cooking", "horror_occult", "history_myth", "internet_meme",
          "fanservice", "abstract", "other"]
ARTS = ["pixel", "cartoon_2d", "anime", "painterly", "3d", "realistic", "minimalist_ui", "mixed_other"]

# Colors (validated categorical palette; see the dataviz notes in the README).
INK, MUTED, GRID = "#1f2328", "#59636e", "#d8dee4"
BLUE, ORANGE, GREEN, RED, PURPLE, GRAY = "#2f6fdf", "#d9730d", "#2e8b57", "#c2410c", "#7c3aed", "#8c959f"


# --------------------------------------------------------------------------- data

def load_frame() -> pd.DataFrame:
    """Every labeled game with outcomes, store facts, tag features and its survey weight."""
    labels = load_labels()
    weights = stratum_weights(labels)
    order = labeling_order().set_index("appid")
    with sqlite3.connect(DB_PATH) as con:
        games = pd.read_sql("SELECT * FROM games", con, parse_dates=["release_date"])
        feats = pd.read_sql("SELECT * FROM tag_features", con)
    d = (labels.drop(columns=["name"])
         .merge(games, on="appid", how="left")
         .merge(feats, on="appid", how="left"))
    d["weight"] = d["appid"].map(weights)
    d["stratum"] = d["appid"].map(order["stratum"])
    d["genre"] = d["genre_fit"].isin(["core", "partial"])
    d["in_model_set"] = d["in_model_set"].astype(bool)
    return d


def load_tags(appids) -> pd.DataFrame:
    with sqlite3.connect(DB_PATH) as con:
        tags = pd.read_sql("SELECT appid, tag, rank FROM tags", con)
    return tags[tags["appid"].isin(set(appids))]


def snapshot_date(games: pd.DataFrame) -> pd.Timestamp:
    """Release date + age in days is the snapshot date for every game."""
    s = (games["release_date"] + pd.to_timedelta(games["age_days"], unit="D")).dropna()
    return s.mode().iloc[0]


# --------------------------------------------------------------------------- weighted helpers

def wmean(x, w) -> float:
    x, w = np.asarray(x, float), np.asarray(w, float)
    ok = ~np.isnan(x)
    return float(np.sum(x[ok] * w[ok]) / np.sum(w[ok])) if ok.any() else np.nan


def wmedian(x, w) -> float:
    x, w = np.asarray(x, float), np.asarray(w, float)
    ok = ~np.isnan(x)
    if not ok.any():
        return np.nan
    x, w = x[ok], w[ok]
    o = np.argsort(x)
    cw = np.cumsum(w[o])
    return float(x[o][np.searchsorted(cw, cw[-1] / 2)])


def kish_ess(w) -> float:
    """Effective sample size of a weighted group: (sum w)^2 / sum w^2."""
    w = np.asarray(w, float)
    return float(w.sum() ** 2 / np.sum(w ** 2)) if len(w) else 0.0


def boot_indices(strata: pd.Series, n_boot: int, seed: int = RNG_SEED):
    """Row positions for stratified bootstrap replicates (resample within each stratum)."""
    rng = np.random.default_rng(seed)
    groups = [np.flatnonzero(strata.values == s) for s in strata.unique()]
    for _ in range(n_boot):
        yield np.concatenate([rng.choice(g, size=len(g), replace=True) for g in groups])


# --------------------------------------------------------------------------- 1. descriptives

def descriptives(d: pd.DataFrame, snap: pd.Timestamp) -> dict:
    out = {}
    fit = d.groupby("genre_fit")["weight"].sum()
    out["genre_fit_share"] = (fit / fit.sum()).round(3).to_dict()
    out["est_tagged_games"] = int(round(d["weight"].sum()))

    g = d[d["genre"]]
    m = g[g["in_model_set"]]
    out["n_genre_labeled"] = int(len(g))
    out["est_genre_games"] = int(round(g["weight"].sum()))
    out["n_model"] = int(len(m))
    out["est_model_games"] = int(round(m["weight"].sum()))
    out["model_rates"] = {
        "paid_for_its_month_50plus": round(wmean(m["paid_for_its_month"], m["weight"]), 4),
        "hit_500plus": round(wmean(m["hit"], m["weight"]), 4),
        "breakout_2000plus": round(wmean(m["breakout"], m["weight"]), 4),
    }
    out["model_median_reviews"] = wmedian(m["total_reviews"], m["weight"])
    out["model_counts"] = {"hits": int(m["hit"].sum()), "breakouts": int(m["breakout"].sum()),
                           "paid_for_its_month": int(m["paid_for_its_month"].sum())}
    for fit_level in ["core", "partial"]:
        s = m[m["genre_fit"] == fit_level]
        out[f"{fit_level}_hit_rate"] = round(wmean(s["hit"], s["weight"]), 4)
        out[f"{fit_level}_median_success"] = round(wmedian(s["success"], s["weight"]), 3)

    # Releases per year (all genre games, any age) and hit rate per year (model set).
    by_year = g.groupby("release_year").agg(est_releases=("weight", "sum"), labeled=("appid", "size"))
    hits = m.groupby("release_year").apply(lambda s: wmean(s["hit"], s["weight"]), include_groups=False)
    by_year["hit_rate"] = hits
    by_year = by_year[by_year.index >= 2015]
    by_year.round(3).to_csv(OUTPUT / "releases_by_year.csv")
    out["releases_by_year"] = by_year["est_releases"].round(0).astype(int).to_dict()

    # Top 30. Every game with 50+ reviews is labeled, so this list is exact, not estimated.
    top = (g.sort_values("total_reviews", ascending=False).head(30)
           [["appid", "name", "release_year", "total_reviews", "pct_positive", "price_usd", "is_free",
             "genre_fit", "theme", "tone", "art_style", "tier"]])
    top.insert(0, "rank", range(1, len(top) + 1))
    top.to_csv(OUTPUT / "top30.csv", index=False)
    out["top30_share_of_reviews"] = round(top["total_reviews"].sum() / g["total_reviews"].sum(), 3)

    _fig_years(by_year)
    return out


# --------------------------------------------------------------------------- 2. theme x tone grid

def cell_table(m: pd.DataFrame, keys: list[str]) -> pd.DataFrame:
    rows = []
    for key, s in m.groupby(keys):
        key = key if isinstance(key, tuple) else (key,)
        best = s.sort_values("total_reviews", ascending=False).iloc[0]
        rows.append({**dict(zip(keys, key)),
                     "n_labeled": len(s),
                     "est_games": s["weight"].sum(),
                     "ess": kish_ess(s["weight"]),
                     "median_success": wmedian(s["success"], s["weight"]),
                     "mean_success": wmean(s["success"], s["weight"]),
                     "rate_50plus": wmean(s["paid_for_its_month"], s["weight"]),
                     "hit_rate": wmean(s["hit"], s["weight"]),
                     "hits": int(s["hit"].sum()),
                     "best_example": best["name"],
                     "best_example_reviews": int(best["total_reviews"]),
                     "small_n": len(s) < SMALL_CELL})
    return pd.DataFrame(rows)


def theme_tone_grid(m: pd.DataFrame) -> pd.DataFrame:
    grid = cell_table(m, ["theme", "tone"])
    grid.round(4).to_csv(OUTPUT / "theme_tone_grid.csv", index=False)
    cell_table(m, ["theme"]).round(4).to_csv(OUTPUT / "by_theme.csv", index=False)
    cell_table(m, ["tone"]).round(4).to_csv(OUTPUT / "by_tone.csv", index=False)
    cell_table(m, ["art_style"]).round(4).to_csv(OUTPUT / "by_art_style.csv", index=False)
    return grid


# --------------------------------------------------------------------------- 3. opportunity score

def fit_beta_prior(k: np.ndarray, n: np.ndarray) -> tuple[float, float]:
    """Beta(a, b) prior for cell hit rates, by maximum beta-binomial marginal likelihood.

    k and n may be fractional (effective hits and effective sample sizes)."""
    def nll(theta):
        a, b = np.exp(theta)
        return -np.sum(special.betaln(k + a, n - k + b) - special.betaln(a, b))
    p0 = max(k.sum() / n.sum(), 1e-3)
    res = optimize.minimize(nll, x0=np.log([p0 * 10, (1 - p0) * 10]), method="Nelder-Mead")
    a, b = np.exp(res.x)
    return float(a), float(b)


def opportunity(g: pd.DataFrame, m: pd.DataFrame, snap: pd.Timestamp, keys: list[str],
                outcome: str = "hit") -> tuple[pd.DataFrame, dict]:
    """Shrunken success rate per cell, weighed against how crowded the cell is.

    Performance: each cell's weighted rate of `outcome`, shrunk toward the genre-wide rate
    with an empirical-Bayes beta prior. Small cells borrow strength from the overall rate,
    so a cell with 2 hits out of 3 games does not top the table on luck.
    Saturation: the cell's share of genre releases in the two years before the snapshot.
    Opportunity = (shrunken rate / overall rate) / sqrt(recent share / median recent share).
    A cell twice as crowded as the typical cell needs about 1.4x the hit rate to score the same;
    crowding is floored at 0.25, so emptiness alone can at most double a cell's score.
    """
    # Trials per cell = estimated games in the cell (weighted count); successes = weighted
    # count reaching the outcome. Every game with 50+ reviews is labeled, so for the 50+, hit
    # and breakout outcomes the success counts are exact and only the cell sizes are estimated.
    rows = []
    for key, s in m.groupby(keys):
        key = key if isinstance(key, tuple) else (key,)
        n = s["weight"].sum()
        k = float((s[outcome] * s["weight"]).sum())
        rows.append({**dict(zip(keys, key)), "n_labeled": len(s), "est_games": n,
                     "successes": k, "raw_rate": k / n})
    t = pd.DataFrame(rows)
    a, b = fit_beta_prior(t["successes"].to_numpy(), t["est_games"].to_numpy())
    t["post_rate"] = (t["successes"] + a) / (t["est_games"] + a + b)
    t["post_lo90"] = stats.beta.ppf(0.05, t["successes"] + a, t["est_games"] - t["successes"] + b)
    t["post_hi90"] = stats.beta.ppf(0.95, t["successes"] + a, t["est_games"] - t["successes"] + b)
    overall = wmean(m[outcome], m["weight"])
    t["lift"] = t["post_rate"] / overall
    t["beats_average_90"] = t["post_lo90"] > overall
    t["trails_average_90"] = t["post_hi90"] < overall

    recent = g[g["release_date"] >= snap - pd.Timedelta(days=RECENT_DAYS)]
    supply = recent.groupby(keys)["weight"].sum()
    t = t.set_index(keys)
    t["recent_releases_est"] = supply.reindex(t.index).fillna(0)
    t["recent_share"] = t["recent_releases_est"] / recent["weight"].sum()
    t = t.reset_index()
    ranked = t["n_labeled"] >= SMALL_CELL
    med_share = t.loc[ranked, "recent_share"].median()
    t["crowding"] = t["recent_share"] / med_share
    # Crowding below a quarter of the typical cell earns no extra credit: an empty niche can be
    # empty because nobody wants it, so emptiness can at most double the score.
    t["opportunity"] = t["lift"] / np.sqrt(t["crowding"].clip(lower=0.25))
    t["small_n"] = ~ranked
    t = t.sort_values(["small_n", "opportunity"], ascending=[True, False])
    prior = {"a": round(a, 3), "b": round(b, 3), "prior_mean": round(a / (a + b), 4),
             "prior_strength_games": round(a + b, 1), "overall_rate": round(overall, 4)}
    return t, prior


# --------------------------------------------------------------------------- 4. regression

PRICE_BINS = [-0.01, 0, 4.99, 9.99, 19.99, np.inf]
PRICE_LABELS = ["free", "under_5", "5_to_10", "10_to_20", "20_plus"]


def design(m: pd.DataFrame, top_tags: list[str] | None = None) -> pd.DataFrame:
    price = np.where(m["is_free"] == 1, 0.0, m["price_usd"])
    bucket = pd.cut(pd.Series(price, index=m.index), PRICE_BINS, labels=PRICE_LABELS).astype("object")
    bucket = bucket.fillna("price_unknown")
    X = pd.DataFrame(index=m.index)
    for lvl in ["free", "5_to_10", "10_to_20", "20_plus", "price_unknown"]:     # ref: under $5
        X[f"price_{lvl}"] = (bucket == lvl).astype(float)
    X["has_demo"] = m["has_demo"].fillna(0).astype(float)
    X["early_access"] = m["early_access"].fillna(0).astype(float)
    X["log_languages"] = np.log(m["n_languages"].fillna(1).clip(lower=1))
    X["release_year_c"] = m["release_year"] - 2023
    X["core_fit"] = (m["genre_fit"] == "core").astype(float)
    X["text_based"] = m["text_based"].astype(float)
    X["desktop_idler"] = m["desktop_idler"].astype(float)
    X["fanservice_flag"] = m["fanservice"].astype(float)
    X["steam_item_farm"] = m["steam_item_farm"].astype(float)
    for t in TONES:
        if t != "neutral":
            X[f"tone_{t}"] = (m["tone"] == t).astype(float)
    for a in ARTS:
        if a != "minimalist_ui":
            X[f"art_{a}"] = (m["art_style"] == a).astype(float)
    for th in THEMES:
        if th != "fantasy":
            X[f"theme_{th}"] = (m["theme"] == th).astype(float)
    if top_tags:
        tags = load_tags(m["appid"])
        for tag in top_tags:
            has = set(tags.loc[tags["tag"] == tag, "appid"])
            X[f"tag_{tag}"] = m["appid"].isin(has).astype(float)
    X = X.loc[:, X.std() > 0]
    return sm.add_constant(X)


def pick_top_tags(m: pd.DataFrame, k: int = 15) -> list[str]:
    tags = load_tags(m["appid"])
    counts = tags[~tags["tag"].isin(DEFINING_TAGS)].groupby("tag")["appid"].nunique()
    return counts.sort_values(ascending=False).head(k).index.tolist()


def coef_table(res, model: str) -> pd.DataFrame:
    ci = res.conf_int()
    t = pd.DataFrame({"model": model, "term": res.params.index, "coef": res.params.values,
                      "se": res.bse.values, "ci_lo": ci[0].values, "ci_hi": ci[1].values,
                      "p": res.pvalues.values})
    if model.startswith("ols"):
        # success is a log scale, so exp(coef) is the multiplier on (reviews + 1)
        t["review_multiplier"] = np.exp(t["coef"])
        t["mult_lo"], t["mult_hi"] = np.exp(t["ci_lo"]), np.exp(t["ci_hi"])
    else:
        t["odds_ratio"] = np.exp(t["coef"])
        t["or_lo"], t["or_hi"] = np.exp(t["ci_lo"]), np.exp(t["ci_hi"])
    return t


def regressions(m: pd.DataFrame) -> dict:
    out = {}
    tables = []
    # A handful of paid games have no price on the store page; too few to estimate a term for.
    no_price = (m["is_free"] != 1) & m["price_usd"].isna()
    out["dropped_no_price"] = int(no_price.sum())
    m = m[~no_price]
    top_tags = pick_top_tags(m)
    for name, tags in [("ols_success", None), ("ols_success_tags", top_tags)]:
        X = design(m, tags)
        res = sm.WLS(m["success"], X, weights=m["weight"]).fit(cov_type="HC1")
        tables.append(coef_table(res, name))
        out[name] = {"n": int(res.nobs), "r2": round(res.rsquared, 3), "adj_r2": round(res.rsquared_adj, 3)}
    X = design(m)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        logit = sm.GLM(m["hit"], X, family=sm.families.Binomial(), var_weights=m["weight"]).fit(cov_type="HC1")
    tables.append(coef_table(logit, "logit_hit"))
    out["logit_hit"] = {"n": int(logit.nobs)}
    coefs = pd.concat(tables, ignore_index=True)
    coefs.round(4).to_csv(OUTPUT / "regression_coefficients.csv", index=False)
    out["top_tags_used"] = top_tags
    out["tree"] = tree_check(m, top_tags)
    _fig_forest(coefs[coefs["model"] == "ols_success"])
    return out, coefs


def tree_check(m: pd.DataFrame, top_tags: list[str]) -> dict:
    """Gradient-boosted trees on the same features: does a flexible model agree?"""
    from sklearn.ensemble import HistGradientBoostingRegressor
    from sklearn.inspection import permutation_importance
    from sklearn.linear_model import LinearRegression
    from sklearn.model_selection import KFold

    X = design(m, top_tags).drop(columns="const")
    y, w = m["success"].to_numpy(), m["weight"].to_numpy()
    kf = KFold(5, shuffle=True, random_state=RNG_SEED)
    r2 = {"linear": [], "trees": []}
    imps = []
    for tr, te in kf.split(X):
        for name, model in [("linear", LinearRegression()),
                            ("trees", HistGradientBoostingRegressor(max_depth=3, learning_rate=0.05,
                                                                    max_iter=300, random_state=RNG_SEED))]:
            model.fit(X.iloc[tr], y[tr], sample_weight=w[tr])
            pred = model.predict(X.iloc[te])
            resid = np.sum(w[te] * (y[te] - pred) ** 2)
            total = np.sum(w[te] * (y[te] - np.average(y[te], weights=w[te])) ** 2)
            r2[name].append(1 - resid / total)
            if name == "trees":
                pi = permutation_importance(model, X.iloc[te], y[te], sample_weight=w[te],
                                            n_repeats=10, random_state=RNG_SEED)
                imps.append(pd.Series(pi.importances_mean, index=X.columns))
    imp = pd.concat(imps, axis=1).mean(axis=1).sort_values(ascending=False)
    imp.rename("permutation_importance").round(4).to_csv(OUTPUT / "tree_importance.csv")
    return {"cv_r2_linear": round(float(np.mean(r2["linear"])), 3),
            "cv_r2_trees": round(float(np.mean(r2["trees"])), 3),
            "top_features": imp.head(10).round(4).to_dict()}


# --------------------------------------------------------------------------- 5. humor / surreal test

def tone_test(g: pd.DataFrame, m: pd.DataFrame, snap: pd.Timestamp, coefs: pd.DataFrame) -> dict:
    """Are humorous and surreal games undersupplied relative to how they perform?

    Supply: share of genre releases (all, and the last two years).
    Performance relative to supply: a tone's share of hits divided by its share of games
    (equivalently its hit rate / the overall hit rate). Above 1 means it wins more than its
    share. Same for the 50+ tier and for mean success. Bootstrap 95% intervals.
    """
    recent = g[g["release_date"] >= snap - pd.Timedelta(days=RECENT_DAYS)]

    def stats_for(s: pd.DataFrame) -> pd.DataFrame:
        tot_w = s["weight"].sum()
        hit_all = wmean(s["hit"], s["weight"])
        p50_all = wmean(s["paid_for_its_month"], s["weight"])
        rows = {}
        for tone in TONES:
            t = s[s["tone"] == tone]
            rows[tone] = {"share_games": t["weight"].sum() / tot_w,
                          "hit_rate": wmean(t["hit"], t["weight"]),
                          "rate_50plus": wmean(t["paid_for_its_month"], t["weight"]),
                          "mean_success": wmean(t["success"], t["weight"]),
                          "hit_lift": wmean(t["hit"], t["weight"]) / hit_all,
                          "lift_50plus": wmean(t["paid_for_its_month"], t["weight"]) / p50_all}
        return pd.DataFrame(rows).T

    point = stats_for(m)
    reps = [stats_for(m.iloc[idx]) for idx in boot_indices(m["stratum"], N_BOOT)]
    stack = np.stack([r.reindex(point.index)[point.columns].to_numpy() for r in reps])
    lo = pd.DataFrame(np.nanpercentile(stack, 2.5, axis=0), index=point.index, columns=point.columns)
    hi = pd.DataFrame(np.nanpercentile(stack, 97.5, axis=0), index=point.index, columns=point.columns)
    table = point.join(lo.add_suffix("_lo")).join(hi.add_suffix("_hi"))
    table["n_labeled"] = m.groupby("tone").size().reindex(table.index)
    table["share_recent_releases"] = (recent.groupby("tone")["weight"].sum() / recent["weight"].sum()).reindex(table.index)
    table["share_all_releases"] = (g.groupby("tone")["weight"].sum() / g["weight"].sum()).reindex(table.index)
    table.index.name = "tone"
    table.round(4).to_csv(OUTPUT / "tone_supply_vs_performance.csv")

    # Supply trend: share of each year's genre releases that are humorous / surreal.
    yr = g[g["release_year"] >= 2018]
    trend = (yr.groupby(["release_year", "tone"])["weight"].sum().unstack(fill_value=0))
    trend = trend.div(trend.sum(axis=1), axis=0)
    trend.round(4).to_csv(OUTPUT / "tone_share_by_year.csv")

    # Regression-adjusted effects (vs neutral), from the main success model and the hit logit.
    adj = {}
    for tone in ["humorous", "surreal", "cozy", "dark", "earnest"]:
        r = coefs[(coefs["model"] == "ols_success") & (coefs["term"] == f"tone_{tone}")].iloc[0]
        h = coefs[(coefs["model"] == "logit_hit") & (coefs["term"] == f"tone_{tone}")].iloc[0]
        adj[tone] = {"review_multiplier": round(r["review_multiplier"], 3),
                     "mult_ci": [round(r["mult_lo"], 3), round(r["mult_hi"], 3)], "p": round(r["p"], 4),
                     "hit_odds_ratio": round(h["odds_ratio"], 3),
                     "or_ci": [round(h["or_lo"], 3), round(h["or_hi"], 3)]}

    _fig_tone(table, trend)
    return {"table": table.round(4).to_dict(orient="index"), "regression_adjusted": adj,
            "trend": trend.round(3).to_dict(orient="index")}


def tag_based_check(snap: pd.Timestamp) -> dict:
    """Same question on every tagged game in the model set, using Steam user tags instead of
    hand labels (independent of the labeler, but noisier and not filtered by genre fit)."""
    with sqlite3.connect(DB_PATH) as con:
        df = pd.read_sql("SELECT g.appid, g.success, g.hit, g.paid_for_its_month, g.in_model_set, "
                         "f.tone_humor_flag, f.tone_surreal_flag FROM games g JOIN tag_features f USING (appid)", con)
    df = df[df["in_model_set"] == 1]
    out = {"n": int(len(df))}
    for flag in ["tone_humor_flag", "tone_surreal_flag"]:
        on, off = df[df[flag] == 1], df[df[flag] == 0]
        rng = np.random.default_rng(RNG_SEED)
        diffs = []
        for _ in range(N_BOOT):
            a = on.iloc[rng.integers(0, len(on), len(on))]
            b = off.iloc[rng.integers(0, len(off), len(off))]
            diffs.append(a["hit"].mean() - b["hit"].mean())
        out[flag] = {"share": round(len(on) / len(df), 4),
                     "hit_rate_on": round(on["hit"].mean(), 4), "hit_rate_off": round(off["hit"].mean(), 4),
                     "hit_diff_ci": [round(float(np.percentile(diffs, 2.5)), 4),
                                     round(float(np.percentile(diffs, 97.5)), 4)],
                     "mean_success_on": round(on["success"].mean(), 3),
                     "mean_success_off": round(off["success"].mean(), 3)}
    return out


# --------------------------------------------------------------------------- figures

def _style(ax):
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(GRID)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=MUTED, labelsize=9)
    ax.yaxis.label.set_color(MUTED)
    ax.xaxis.label.set_color(MUTED)


def _fig_years(by_year: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(8, 4))
    yrs = by_year.index.astype(int)
    ax.bar(yrs, by_year["est_releases"], color=BLUE, width=0.7)
    ax.set_ylabel("Estimated releases (incremental genre)")
    ax2 = ax.twinx()
    ax2.plot(yrs, by_year["hit_rate"] * 100, color=ORANGE, marker="o", lw=2)
    ax2.set_ylabel("Hit rate, 500+ reviews (%)", color=ORANGE)
    ax2.tick_params(colors=ORANGE, labelsize=9)
    for s in ["top"]:
        ax2.spines[s].set_visible(False)
    _style(ax)
    ax.set_title("Releases are surging; the share reaching 500 reviews has fallen", loc="left", color=INK, fontsize=12)
    fig.text(0.01, 0.01, "Hit rate: games 6+ months old only (2026 = January to mid-June releases). Older games have had longer "
             "to collect reviews, and delisted ones are missing.", color=MUTED, fontsize=7.5)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIG / "releases_and_hit_rate_by_year.png", dpi=150)
    plt.close(fig)


def _fig_grid(grid_post: pd.DataFrame) -> None:
    pv = grid_post.pivot(index="theme", columns="tone", values="post_rate").reindex(index=THEMES, columns=TONES)
    nn = grid_post.pivot(index="theme", columns="tone", values="n_labeled").reindex(index=THEMES, columns=TONES)
    fig, ax = plt.subplots(figsize=(8.5, 7))
    im = ax.imshow(pv.to_numpy() * 100, cmap="Blues", aspect="auto")
    for i in range(pv.shape[0]):
        for j in range(pv.shape[1]):
            n = nn.iat[i, j]
            if pd.isna(n):
                ax.text(j, i, "–", ha="center", va="center", color=MUTED, fontsize=8)
                continue
            v = pv.iat[i, j] * 100
            small = n < SMALL_CELL
            dark_bg = im.norm(v) > 0.55
            color = MUTED if small else ("white" if dark_bg else INK)
            ax.text(j, i, f"{v:.0f}%\nn={int(n)}" + ("*" if small else ""), ha="center", va="center",
                    fontsize=7.5, color=color, fontstyle="italic" if small else "normal")
    ax.set_xticks(range(len(TONES)), TONES)
    ax.set_yticks(range(len(THEMES)), THEMES)
    ax.tick_params(colors=MUTED, labelsize=9, length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    cb = fig.colorbar(im, ax=ax, shrink=0.7)
    cb.set_label("Shrunken hit rate (%)", color=MUTED)
    cb.outline.set_visible(False)
    ax.set_title("Hit rate by theme and tone (empirical-Bayes shrunk)", loc="left", color=INK, fontsize=12)
    fig.text(0.01, 0.01, "* fewer than 5 labeled games: shown faded, not ranked. Released 6+ months before snapshot.",
             color=MUTED, fontsize=8)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(FIG / "theme_tone_hit_rate.png", dpi=150)
    plt.close(fig)


def _fig_opportunity(themes: pd.DataFrame, tones: pd.DataFrame) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), sharey=False)
    for ax, t, key, title in [(axes[0], themes, "theme", "Themes"), (axes[1], tones, "tone", "Tones")]:
        t = t[~t["small_n"]]
        x = t["recent_share"] * 100
        y = t["post_rate"] * 100
        ax.scatter(x, y, s=np.sqrt(t["n_labeled"]) * 12, color=BLUE, alpha=0.7, edgecolor="white")
        ax.errorbar(x, y, yerr=[(t["post_rate"] - t["post_lo90"]) * 100, (t["post_hi90"] - t["post_rate"]) * 100],
                    fmt="none", ecolor=GRID, lw=1, zorder=0)
        # Stagger labels of points that sit close together so they do not overlap.
        placed = []
        for _, r in t.sort_values("post_rate").iterrows():
            px, py = r["recent_share"] * 100, r["post_rate"] * 100
            dy = 3
            while any(abs(px - qx) < 2.2 and abs(py + dy / 25 - qy) < 0.18 for qx, qy in placed):
                dy -= 9
            placed.append((px, py + dy / 25))
            ax.annotate(r[key], (px, py), fontsize=8, color=INK, xytext=(5, dy), textcoords="offset points")
        overall = t["post_rate"].mean()
        ax.axhline(t.attrs.get("overall", overall) * 100, color=MUTED, ls="--", lw=1)
        ax.set_xlabel("Share of genre releases, last 2 years (%)")
        ax.set_ylabel("Shrunken hit rate (%), 90% interval")
        ax.set_title(title, loc="left", color=INK, fontsize=11)
        _style(ax)
    fig.suptitle("Upper left = performs well and is not crowded", x=0.01, ha="left", color=INK, fontsize=12)
    fig.tight_layout()
    fig.savefig(FIG / "opportunity_scatter.png", dpi=150)
    plt.close(fig)


PRETTY = {
    "price_free": "Free to play (vs under $5)", "price_5_to_10": "$5 to $9.99", "price_10_to_20": "$10 to $19.99",
    "price_20_plus": "$20 or more", "has_demo": "Has a demo", "early_access": "Early Access",
    "log_languages": "Languages (per 2.7x more)", "release_year_c": "Release year (per year)",
    "core_fit": "Core incremental (vs partial)", "text_based": "Text-based / UI-only",
    "desktop_idler": "Desktop / taskbar idler", "fanservice_flag": "Fanservice flag",
    "steam_item_farm": "Steam item-drop clicker",
}


def _fig_forest(c: pd.DataFrame) -> None:
    c = c[c["term"] != "const"].copy()
    c = c.sort_values("coef")
    fig, ax = plt.subplots(figsize=(7.5, 0.24 * len(c) + 1.2))
    y = np.arange(len(c))
    sig = (c["ci_lo"] > 0) | (c["ci_hi"] < 0)
    colors = np.where(sig, np.where(c["coef"] > 0, BLUE, RED), GRAY)
    ax.hlines(y, c["mult_lo"], c["mult_hi"], color=colors, lw=1.5)
    ax.scatter(c["review_multiplier"], y, color=colors, s=18, zorder=3)
    ax.axvline(1, color=MUTED, lw=1)
    ax.set_xscale("log")
    ax.set_yticks(y, [PRETTY.get(t, t.replace("_", " ")) for t in c["term"]])
    ax.set_xlabel("Multiplier on reviews (log scale), 95% CI, HC1 robust")
    _style(ax)
    ax.set_title("What predicts age-adjusted reviews (weighted least squares)", loc="left", color=INK, fontsize=11)
    fig.text(0.01, 0.005, "Gray: interval crosses 1. Refs: price under $5, neutral tone, minimalist UI art, fantasy theme, partial fit.",
             color=MUTED, fontsize=7.5)
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    fig.savefig(FIG / "regression_forest.png", dpi=150)
    plt.close(fig)


def _fig_tone(table: pd.DataFrame, trend: pd.DataFrame) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axes[0]
    t = table.reindex(TONES)
    x = np.arange(len(t))
    ax.bar(x - 0.2, t["share_games"] * 100, width=0.4, color=GRAY, label="Share of games")
    hit_share = t["share_games"] * t["hit_lift"] * 100
    lo = t["share_games"] * t["hit_lift_lo"] * 100
    hi = t["share_games"] * t["hit_lift_hi"] * 100
    ax.bar(x + 0.2, hit_share, width=0.4, color=BLUE, label="Share of hits")
    ax.errorbar(x + 0.2, hit_share, yerr=[hit_share - lo, hi - hit_share], fmt="none", ecolor=INK, lw=1)
    ax.set_xticks(x, TONES)
    ax.set_ylabel("% of model-set games")
    ax.legend(frameon=False, fontsize=9)
    ax.set_title("Supply vs hits by tone (95% bootstrap CI)", loc="left", color=INK, fontsize=11)
    _style(ax)
    ax = axes[1]
    cols = {"humorous": ORANGE, "surreal": PURPLE, "cozy": GREEN, "neutral": GRAY, "dark": RED, "earnest": BLUE}
    for tone in TONES:
        if tone in trend:
            ax.plot(trend.index.astype(int), trend[tone] * 100, color=cols[tone], lw=2.2 if tone in ("humorous", "surreal") else 1.2,
                    label=tone, alpha=1 if tone in ("humorous", "surreal") else 0.6)
    ax.set_ylabel("% of that year's genre releases")
    ax.legend(frameon=False, fontsize=8, ncol=3)
    ax.set_title("Tone share of releases by year", loc="left", color=INK, fontsize=11)
    _style(ax)
    fig.tight_layout()
    fig.savefig(FIG / "tone_supply_vs_hits.png", dpi=150)
    plt.close(fig)


# --------------------------------------------------------------------------- driver

def run_analysis() -> dict:
    OUTPUT.mkdir(exist_ok=True)
    FIG.mkdir(exist_ok=True)
    d = load_frame()
    snap = snapshot_date(d)
    g = d[d["genre"]].copy()
    m = g[g["in_model_set"]].copy()
    d.drop(columns=[c for c in d.columns if c in ("about_text", "short_description")]).to_csv(
        OUTPUT / "labeled_games.csv", index=False)

    res = {"snapshot": str(snap.date())}
    res["descriptives"] = descriptives(d, snap)

    grid = theme_tone_grid(m)
    grid_opp, grid_prior = opportunity(g, m, snap, ["theme", "tone"])
    theme_opp, theme_prior = opportunity(g, m, snap, ["theme"])
    tone_opp, tone_prior = opportunity(g, m, snap, ["tone"])
    art_opp, _ = opportunity(g, m, snap, ["art_style"])
    grid_opp50, _ = opportunity(g, m, snap, ["theme", "tone"], outcome="paid_for_its_month")
    grid_opp.round(4).to_csv(OUTPUT / "opportunity_theme_tone.csv", index=False)
    theme_opp.round(4).to_csv(OUTPUT / "opportunity_theme.csv", index=False)
    tone_opp.round(4).to_csv(OUTPUT / "opportunity_tone.csv", index=False)
    art_opp.round(4).to_csv(OUTPUT / "opportunity_art_style.csv", index=False)
    both = grid_opp.merge(grid_opp50[["theme", "tone", "opportunity"]], on=["theme", "tone"], suffixes=("", "_50plus"))
    both = both[~both["small_n"]]
    res["opportunity"] = {
        "prior_theme_tone": grid_prior, "prior_theme": theme_prior, "prior_tone": tone_prior,
        "rank_agreement_hit_vs_50plus_spearman": round(both["opportunity"].corr(both["opportunity_50plus"], method="spearman"), 3),
        "top_cells": grid_opp[~grid_opp["small_n"]].head(8)[["theme", "tone", "n_labeled", "post_rate", "lift",
                                                             "recent_share", "opportunity", "beats_average_90", "trails_average_90"]].round(3).to_dict(orient="records"),
        "bottom_cells": grid_opp[~grid_opp["small_n"]].tail(5)[["theme", "tone", "n_labeled", "post_rate", "lift",
                                                                "recent_share", "opportunity", "beats_average_90", "trails_average_90"]].round(3).to_dict(orient="records"),
        "themes": theme_opp[["theme", "n_labeled", "post_rate", "lift", "recent_share", "opportunity", "beats_average_90", "trails_average_90"]].round(3).to_dict(orient="records"),
        "tones": tone_opp[["tone", "n_labeled", "post_rate", "lift", "recent_share", "opportunity", "beats_average_90", "trails_average_90"]].round(3).to_dict(orient="records"),
        "art": art_opp[["art_style", "n_labeled", "post_rate", "lift", "recent_share", "opportunity", "beats_average_90", "trails_average_90"]].round(3).to_dict(orient="records"),
        "cells_small_n": int(grid_opp["small_n"].sum()), "cells_total": int(len(grid_opp)),
    }
    _fig_grid(grid_opp)
    theme_opp.attrs["overall"] = theme_prior["overall_rate"]
    tone_opp.attrs["overall"] = tone_prior["overall_rate"]
    _fig_opportunity(theme_opp, tone_opp)

    reg, coefs = regressions(m)
    res["regression"] = reg
    key_terms = coefs[coefs["model"] == "ols_success"].set_index("term")
    res["regression"]["ols_key_terms"] = key_terms[["review_multiplier", "mult_lo", "mult_hi", "p"]].round(3).to_dict(orient="index")

    res["tone_test"] = tone_test(g, m, snap, coefs)
    res["tag_based_check"] = tag_based_check(snap)

    with open(OUTPUT / "results.json", "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2, default=float, ensure_ascii=False)
    _print(res)
    return res


def _print(res: dict) -> None:
    d = res["descriptives"]
    print(f"Snapshot {res['snapshot']}. Genre games (core+partial): ~{d['est_genre_games']:,} est., "
          f"{d['n_genre_labeled']:,} labeled; model set {d['n_model']:,} labeled (~{d['est_model_games']:,} est.)")
    print("Genre-fit share of all tagged games:", d["genre_fit_share"])
    print("Model-set rates:", d["model_rates"], "median reviews", d["model_median_reviews"])
    o = res["opportunity"]
    print("Beta prior (theme x tone):", o["prior_theme_tone"], " rank agreement hit vs 50+:",
          o["rank_agreement_hit_vs_50plus_spearman"])
    print("Top cells:")
    for r in o["top_cells"]:
        print("  ", r)
    print("Tones:")
    for r in o["tones"]:
        print("  ", r)
    print("Themes:")
    for r in o["themes"]:
        print("  ", r)
    print("Regression:", {k: v for k, v in res["regression"].items() if k not in ("ols_key_terms",)})
    print("Tone test (regression-adjusted vs neutral):")
    for k, v in res["tone_test"]["regression_adjusted"].items():
        print("  ", k, v)
    print("Tone table:")
    print(pd.DataFrame(res["tone_test"]["table"]).T[["n_labeled", "share_games", "share_recent_releases", "hit_rate",
                                                   "hit_lift", "hit_lift_lo", "hit_lift_hi", "lift_50plus",
                                                   "lift_50plus_lo", "lift_50plus_hi", "mean_success"]].round(3).to_string())
    print("Tag-based check:", res["tag_based_check"])
