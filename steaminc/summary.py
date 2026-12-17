"""Phase 1 checkpoint: dataset size, review distribution, tiers and data-quality checks."""
from __future__ import annotations

import sqlite3

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from .config import DB_PATH, OUTPUT


def _section(title: str) -> None:
    print(f"\n## {title}")


def print_summary() -> None:
    with sqlite3.connect(DB_PATH) as con:
        apps = pd.read_sql("SELECT * FROM apps", con)
        games = pd.read_sql("SELECT * FROM games", con, parse_dates=["release_date"])
        n_tagged = pd.read_sql("SELECT COUNT(DISTINCT appid) n FROM tags", con)["n"][0]

    _section("Funnel: candidate appids -> analysis set")
    print(f"candidate appids: {len(apps):,}")
    print(apps["status"].value_counts().to_string())
    print(f"games in analysis set: {len(games):,}")

    _section("Total reviews (store summary, all languages)")
    r = games["total_reviews"]
    qs = [0.1, 0.25, 0.5, 0.75, 0.9, 0.95, 0.99]
    print(pd.Series(r.quantile(qs).round(0).astype(int).values, index=[f"p{int(q*100)}" for q in qs]).to_string())
    print(f"mean {r.mean():,.0f}   max {r.max():,} ({games.loc[r.idxmax(), 'name']})")
    print(f"games with 0 reviews: {(r == 0).sum():,} ({(r == 0).mean():.1%})")
    print(f"games with <10 reviews (Steam shows no score): {(r < 10).sum():,} ({(r < 10).mean():.1%})")

    _section("Outcome tiers")
    order = ["below_50", "paid_for_its_month", "hit", "breakout"]
    tiers = games["tier"].value_counts().reindex(order).fillna(0).astype(int)
    print(pd.DataFrame({"games": tiers, "share": (tiers / len(games)).round(3)}).to_string())
    print(f"50+ reviews (paid for its month): {games['paid_for_its_month'].sum():,} ({games['paid_for_its_month'].mean():.1%})")
    print(f"500+ reviews (hit):               {games['hit'].sum():,} ({games['hit'].mean():.1%})")
    print(f"2,000+ reviews (breakout):        {games['breakout'].sum():,} ({games['breakout'].mean():.1%})")

    _section("By release year")
    by_year = games.groupby("release_year").agg(
        games=("appid", "size"), median_reviews=("total_reviews", "median"),
        hit_rate=("hit", "mean"), mean_log_reviews=("log_reviews", "mean"))
    print(by_year.round(3).to_string())

    _section("Data quality")
    young = games["age_days"] < 90
    print(f"released < 90 days before snapshot (outcomes not settled): {young.sum():,}")
    print(f"no Steam tags: {len(games) - n_tagged:,}")
    print(f"in model set (released >= 182 days before snapshot): {games['in_model_set'].sum():,}")
    print(f"price missing (paid game with no price_overview): {games['price_usd'].isna().sum():,}")
    print(f"free-to-play: {games['is_free'].sum():,}   early access: {games['early_access'].sum():,}   "
          f"has demo: {games['has_demo'].sum():,}")
    print(f"adult-content descriptors: {games['adult_content'].sum():,}")
    print(f"review totals counting all purchases (dev opt-in): {games['reviews_count_all_purchases'].sum():,}")
    dup = games[games.duplicated("name", keep=False)]
    print(f"duplicate names: {dup['name'].nunique():,} names on {len(dup):,} appids")
    both = games.dropna(subset=["spy_reviews"])
    both = both[both["total_reviews"] >= 50]
    if len(both):
        ratio = both["spy_reviews"] / both["total_reviews"]
        corr = np.corrcoef(np.log1p(both["spy_reviews"]), np.log1p(both["total_reviews"]))[0, 1]
        print(f"cross-check vs SteamSpy positive+negative (games with 50+ reviews, n={len(both):,}): "
              f"log-corr {corr:.3f}, median ratio {ratio.median():.2f}, "
              f"ratio outside 0.5-2: {((ratio < 0.5) | (ratio > 2)).sum():,}")
    print(f"success vs reviews_per_month (Spearman): "
          f"{games['success'].corr(games['reviews_per_month'], method='spearman'):.3f}")

    _plot(games)


def _plot(games: pd.DataFrame) -> None:
    OUTPUT.mkdir(exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    ax = axes[0]
    ax.hist(np.log10(games["total_reviews"] + 1), bins=50, color="#4C72B0")
    for x, label in [(50, "50"), (500, "500 hit"), (2000, "2k breakout")]:
        ax.axvline(np.log10(x + 1), color="#C44E52", lw=1, ls="--")
        ax.text(np.log10(x + 1), ax.get_ylim()[1] * 0.95, f" {label}", fontsize=8, color="#C44E52")
    ax.set_xlabel("log10(total reviews + 1)")
    ax.set_ylabel("games")
    ax.set_title("Review distribution")
    ax = axes[1]
    by_year = games.groupby("release_year").agg(n=("appid", "size"), hit=("hit", "mean"))
    ax.bar(by_year.index, by_year["n"], color="#8C8C8C")
    ax.set_ylabel("games released")
    ax2 = ax.twinx()
    ax2.plot(by_year.index, by_year["hit"] * 100, color="#C44E52", marker="o")
    ax2.set_ylabel("hit rate (%)", color="#C44E52")
    ax.set_title("Releases and hit rate by year")
    fig.tight_layout()
    path = OUTPUT / "phase1_reviews.png"
    fig.savefig(path, dpi=150)
    print(f"\nfigure: {path}")
