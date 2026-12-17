"""Deep dive: 3D incremental games released in 2026.

The main analysis models only games 6+ months old, which leaves out most of 2026. Here every
2026 genre game is compared with games released in the SAME calendar month, so a game out for
three weeks is judged against other three-week-old games, not against January releases.

Population: hand-labeled core+partial games released in 2026, weighted by sampling stratum.
"3D" = hand label art_style == "3d". A tag-based check uses Steam's "3D" tag on all 2026 games.

    python -m steaminc deepdive-3d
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

from .analysis import (BLUE, GRAY, INK, MUTED, ORANGE, N_BOOT, OUTPUT, PRICE_BINS, PRICE_LABELS,
                       RNG_SEED, _style, boot_indices, load_frame, wmean, wmedian)
from .config import DB_PATH

OUT = OUTPUT / "deepdive_3d"
YEAR = 2026


def _frame() -> pd.DataFrame:
    d = load_frame()
    g = d[d["genre"] & (d["release_year"] == YEAR)].copy()
    g["month"] = g["release_date"].dt.month
    g["is_3d"] = (g["art_style"] == "3d").astype(int)
    price = np.where(g["is_free"] == 1, 0.0, g["price_usd"])
    g["price_band"] = pd.cut(pd.Series(price, index=g.index), PRICE_BINS, labels=PRICE_LABELS).astype("object")
    g["log_reviews"] = np.log1p(g["total_reviews"])
    return g


def _month_table(g: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for mo, s in g.groupby("month"):
        a, b = s[s["is_3d"] == 1], s[s["is_3d"] == 0]
        rows.append({"month": mo, "est_releases": s["weight"].sum(), "est_3d": a["weight"].sum(),
                     "share_3d": a["weight"].sum() / s["weight"].sum(), "labeled_3d": len(a),
                     "rate50_3d": wmean(a["paid_for_its_month"], a["weight"]),
                     "rate50_other": wmean(b["paid_for_its_month"], b["weight"]),
                     "hit_3d": wmean(a["hit"], a["weight"]), "hit_other": wmean(b["hit"], b["weight"]),
                     "median_reviews_3d": wmedian(a["total_reviews"], a["weight"]),
                     "median_reviews_other": wmedian(b["total_reviews"], b["weight"]),
                     "hits_3d": int(a["hit"].sum()), "hits_other": int(b["hit"].sum())})
    return pd.DataFrame(rows)


def _obs_over_expected(g: pd.DataFrame, outcome: str) -> float:
    """3D games' successes divided by what they'd have at their own month's non-3D rate."""
    rate = g[g["is_3d"] == 0].groupby("month").apply(lambda s: wmean(s[outcome], s["weight"]), include_groups=False)
    a = g[g["is_3d"] == 1]
    expected = (a["month"].map(rate).fillna(0) * a["weight"]).sum()
    return float((a[outcome] * a["weight"]).sum() / expected) if expected else np.nan


def _ratios(g: pd.DataFrame) -> dict:
    out = {}
    strata = g["stratum"].reset_index(drop=True)
    gg = g.reset_index(drop=True)
    for oc in ["paid_for_its_month", "hit", "breakout"]:
        point = _obs_over_expected(gg, oc)
        reps = [_obs_over_expected(gg.iloc[idx], oc) for idx in boot_indices(strata, N_BOOT)]
        out[oc] = {"obs_over_expected": round(point, 3),
                   "ci95": [round(float(np.nanpercentile(reps, 2.5)), 3), round(float(np.nanpercentile(reps, 97.5)), 3)]}
    return out


def _design(g: pd.DataFrame, extra: list[str]) -> pd.DataFrame:
    X = pd.get_dummies(g["month"].astype(int), prefix="m", drop_first=True, dtype=float)
    X["is_3d"] = g["is_3d"].astype(float)
    for lvl in ["free", "5_to_10", "10_to_20", "20_plus"]:
        X[f"price_{lvl}"] = (g["price_band"] == lvl).astype(float)
    X["has_demo"] = g["has_demo"].fillna(0).astype(float)
    X["log_languages"] = np.log(g["n_languages"].fillna(1).clip(lower=1))
    X["core_fit"] = (g["genre_fit"] == "core").astype(float)
    X["steam_item_farm"] = g["steam_item_farm"].astype(float)
    if "tone" in extra:
        for t in ["humorous", "surreal", "cozy", "dark", "earnest"]:
            X[f"tone_{t}"] = (g["tone"] == t).astype(float)
    X = X.loc[:, X.std() > 0]
    return sm.add_constant(X)


def _regressions(g: pd.DataFrame) -> pd.DataFrame:
    g = g[~((g["is_free"] != 1) & g["price_usd"].isna())]
    tables = []
    specs = [("ols_raw", [], False), ("ols_controls", ["controls"], True), ("ols_controls_tone", ["tone"], True)]
    for name, extra, controls in specs:
        X = _design(g, extra) if controls else sm.add_constant(
            pd.get_dummies(g["month"].astype(int), prefix="m", drop_first=True, dtype=float).assign(is_3d=g["is_3d"].astype(float)))
        res = sm.WLS(g["log_reviews"], X, weights=g["weight"]).fit(cov_type="HC1")
        ci = res.conf_int()
        tables.append(pd.DataFrame({"model": name, "term": res.params.index, "coef": res.params.values,
                                    "multiplier": np.exp(res.params.values), "mult_lo": np.exp(ci[0].values),
                                    "mult_hi": np.exp(ci[1].values), "p": res.pvalues.values, "n": int(res.nobs)}))
    for oc in ["paid_for_its_month", "hit"]:
        X = _design(g, ["tone"])
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            res = sm.GLM(g[oc], X, family=sm.families.Binomial(), var_weights=g["weight"]).fit(cov_type="HC1")
        ci = res.conf_int()
        tables.append(pd.DataFrame({"model": f"logit_{oc}", "term": res.params.index, "coef": res.params.values,
                                    "multiplier": np.exp(res.params.values), "mult_lo": np.exp(ci[0].values),
                                    "mult_hi": np.exp(ci[1].values), "p": res.pvalues.values, "n": int(res.nobs)}))
    return pd.concat(tables, ignore_index=True)


def _within_3d(g: pd.DataFrame) -> pd.DataFrame:
    """Which traits go with success among 2026 3D games (descriptive; small n)."""
    a = g[g["is_3d"] == 1].copy()
    a["half"] = np.where(a["month"] <= 6, "Jan-Jun", "Jul-Dec")
    a["demo"] = np.where(a["has_demo"] == 1, "has demo", "no demo")
    rows = []
    for col in ["price_band", "tone", "theme", "genre_fit", "demo", "half"]:
        for lvl, s in a.groupby(col):
            rows.append({"trait": col, "level": lvl, "n_labeled": len(s), "est_games": round(s["weight"].sum(), 1),
                         "rate_50plus": wmean(s["paid_for_its_month"], s["weight"]),
                         "hit_rate": wmean(s["hit"], s["weight"]), "hits": int(s["hit"].sum()),
                         "median_reviews": wmedian(s["total_reviews"], s["weight"]),
                         "median_pct_positive": wmedian(s["pct_positive"], s["weight"])})
    return pd.DataFrame(rows)


def _tag_check() -> pd.DataFrame:
    """Steam's '3D' tag on every 2026 tagged game (no sampling, no genre filter)."""
    with sqlite3.connect(DB_PATH) as con:
        t = pd.read_sql(f"SELECT g.release_date, g.total_reviews, g.hit, g.paid_for_its_month, f.art_3d_flag "
                        f"FROM games g JOIN tag_features f USING (appid) WHERE g.release_year = {YEAR}", con,
                        parse_dates=["release_date"])
    t["month"] = t["release_date"].dt.month
    return (t.groupby(["month", "art_3d_flag"])
            .agg(n=("hit", "size"), rate_50plus=("paid_for_its_month", "mean"), hit_rate=("hit", "mean"),
                 median_reviews=("total_reviews", "median"))
            .unstack("art_3d_flag"))


def _prior_years(d: pd.DataFrame) -> pd.DataFrame:
    """3D share of genre releases and its hit rate, by year (games 6+ months old for rates)."""
    g = d[d["genre"] & (d["release_year"] >= 2020)]
    rows = []
    for yr, s in g.groupby("release_year"):
        a = s[s["art_style"] == "3d"]
        m = s[s["in_model_set"]]
        ma = m[m["art_style"] == "3d"]
        rows.append({"year": int(yr), "share_3d": a["weight"].sum() / s["weight"].sum(),
                     "hit_3d_6mo_plus": wmean(ma["hit"], ma["weight"]) if len(ma) else np.nan,
                     "hit_all_6mo_plus": wmean(m["hit"], m["weight"]) if len(m) else np.nan,
                     "labeled_3d": len(a)})
    return pd.DataFrame(rows)


def _quarter_table(g: pd.DataFrame) -> pd.DataFrame:
    g = g.assign(quarter="Q" + ((g["month"] - 1) // 3 + 1).astype(str))
    rows = []
    for (q, is3d), s in g.groupby(["quarter", "is_3d"]):
        rows.append({"quarter": q, "is_3d": is3d, "n_labeled": len(s), "est_games": s["weight"].sum(),
                     "rate_50plus": wmean(s["paid_for_its_month"], s["weight"]),
                     "hit_rate": wmean(s["hit"], s["weight"]), "hits": int(s["hit"].sum()),
                     "breakout_rate": wmean(s["breakout"], s["weight"]), "breakouts": int(s["breakout"].sum())})
    return pd.DataFrame(rows)


def _figure(mt: pd.DataFrame, qt: pd.DataFrame) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axes[0]
    ax.bar(mt["month"], mt["share_3d"] * 100, color=BLUE, width=0.7)
    ax.set_xticks(range(1, 13), list("JFMAMJJASOND"))
    ax.set_ylabel("3D share of genre releases (%)")
    ax.set_title("3D share of incremental releases, 2026", loc="left", color=INK, fontsize=11)
    _style(ax)
    ax = axes[1]
    qs = ["Q1", "Q2", "Q3", "Q4"]
    x = np.arange(4)
    for off, flag, color, label in [(-0.2, 1, BLUE, "3D"), (0.2, 0, GRAY, "Other art styles")]:
        s = qt[qt["is_3d"] == flag].set_index("quarter").reindex(qs)
        bars = ax.bar(x + off, s["hit_rate"] * 100, width=0.4, color=color, label=label)
        for b, h in zip(bars, s["hits"]):
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.15, f"{int(h)}", ha="center",
                    fontsize=8, color=MUTED)
    ax.set_xticks(x, qs)
    ax.set_ylabel("Reached 500+ reviews (%)")
    ax.legend(frameon=False, fontsize=9)
    ax.set_title("Hit rate by release quarter (labels = number of hits)", loc="left", color=INK, fontsize=11)
    _style(ax)
    fig.text(0.01, 0.01, "Weighted estimates from hand labels. Later quarters are still collecting reviews; "
             "compare 3D and other within a quarter, not across quarters.", color=MUTED, fontsize=7.5)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(OUT / "3d_2026_by_month.png", dpi=150)
    plt.close(fig)


def run_deepdive_3d() -> dict:
    OUT.mkdir(parents=True, exist_ok=True)
    d = load_frame()
    g = _frame()
    a = g[g["is_3d"] == 1]
    res = {"n_genre_2026_labeled": len(g), "est_genre_2026": round(g["weight"].sum()),
           "n_3d_labeled": len(a), "est_3d": round(a["weight"].sum()),
           "share_3d": round(a["weight"].sum() / g["weight"].sum(), 4),
           "counts_3d": {"50plus": int(a["paid_for_its_month"].sum()), "hits": int(a["hit"].sum()),
                         "breakouts": int(a["breakout"].sum())},
           "counts_other": {"50plus": int(g.loc[g.is_3d == 0, "paid_for_its_month"].sum()),
                            "hits": int(g.loc[g.is_3d == 0, "hit"].sum()),
                            "breakouts": int(g.loc[g.is_3d == 0, "breakout"].sum())},
           "pct_positive_median": {"3d": wmedian(a["pct_positive"], a["weight"]),
                                   "other": wmedian(g.loc[g.is_3d == 0, "pct_positive"], g.loc[g.is_3d == 0, "weight"])},
           "paid_share": {"3d": round(1 - wmean(a["is_free"], a["weight"]), 3),
                          "other": round(1 - wmean(g.loc[g.is_3d == 0, "is_free"], g.loc[g.is_3d == 0, "weight"]), 3)}}
    mt = _month_table(g)
    mt.round(4).to_csv(OUT / "by_month.csv", index=False)
    res["month_adjusted_ratio"] = _ratios(g)
    coefs = _regressions(g)
    coefs.round(4).to_csv(OUT / "regressions.csv", index=False)
    res["is_3d_effect"] = coefs[coefs["term"] == "is_3d"][["model", "multiplier", "mult_lo", "mult_hi", "p", "n"]] \
        .round(3).to_dict(orient="records")
    w = _within_3d(g)
    w.round(4).to_csv(OUT / "within_3d_traits.csv", index=False)
    _tag_check().round(4).to_csv(OUT / "tag_check_by_month.csv")
    py = _prior_years(d)
    py.round(4).to_csv(OUT / "3d_by_year.csv", index=False)
    res["by_year"] = py.round(3).to_dict(orient="records")
    top = (a.sort_values("total_reviews", ascending=False)
           [["appid", "name", "release_date", "total_reviews", "pct_positive", "price_usd", "is_free",
             "has_demo", "n_languages", "genre_fit", "theme", "tone", "tier"]].head(30))
    top["release_date"] = top["release_date"].dt.date
    top.to_csv(OUT / "top_3d_2026.csv", index=False)
    qt = _quarter_table(g)
    qt.round(4).to_csv(OUT / "by_quarter.csv", index=False)
    _figure(mt, qt)
    print(qt.round(3).to_string())
    with open(OUT / "results.json", "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2, default=float)
    pd.set_option("display.width", 200)
    print(json.dumps(res, indent=1, default=float))
    print(mt.round(3).to_string())
    print(w.round(3).to_string())
    print(coefs[coefs.term.str.startswith(("is_3d", "price", "has_demo", "log_lang", "tone", "core"))]
          .round(3).to_string())
    return res
