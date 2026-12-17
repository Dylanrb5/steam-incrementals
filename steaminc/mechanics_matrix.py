"""Feature matrix for 14 popular 3D incrementals, hand-coded from guides and wikis.

Inputs (hand codes; see report_3d_game_loops.md for the definitions and sources):
* labels/mechanics_3d_features.csv  one row per game, one column per mechanic (1 / 0 / ?)
* labels/mechanics_3d_upgrades.csv  one row per game, one column per upgradeable-parameter family
* labels/mechanics_3d_*_comparison.csv  the same codes for 20 low-review games of the same format,
  a seeded random draw from labels/mechanics_3d_comparison_pool.csv (coded from store text and
  Steam reviews only, since these games have no guides)
* labels/mechanics_3d_features_storeonly.csv  all 34 games re-coded from Steam store text alone, so
  both sets rest on the same kind of source (a check on the uneven-coverage problem)

"0" means the mechanic was not found in the sources read, not that it is proven absent.
"?" means the sources were too thin or disagreed. Review counts and ratings come from the
project database (snapshot 2026-12-15). Co-op is checked against Steam's store categories.

    python -m steaminc matrix
"""
from __future__ import annotations

import sqlite3

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Rectangle
from scipy.stats import fisher_exact, mannwhitneyu, spearmanr

from .analysis import BLUE, GRAY, GRID, INK, MUTED, ORANGE
from .config import DATA, ROOT

OUT = ROOT / "output" / "deepdive_3d" / "mechanics_matrix"
LABELS = ROOT / "labels"

# Column groups and display names, in display order.
FEATURE_GROUPS = {
    "Source": {"finite_pile": "Finite pile", "renewable_source": "Renewable source",
               "terrain_harvest": "Terrain harvest", "completion_counter": "Countdown counter"},
    "Conversion": {"multi_step_chain": "Multi-step chain", "value_processing": "Value-add path"},
    "Player": {"tool_ladder": "Tool ladder", "active_abilities": "Active abilities"},
    "Automation": {"worker_units": "Worker bots", "specialized_roles": "Specialised roles",
                   "producer_units": "Producer units", "fixed_machines": "Fixed machines",
                   "built_logistics": "Player-built logistics"},
    "Pressure": {"leash": "Leash", "session_timer": "Shift timer", "failure_penalty": "Failure penalty",
                 "hazards": "Hazards", "directed_objectives": "Work orders"},
    "Progression": {"spatial_gates": "Spatial gates", "material_layers": "Material layers",
                    "skill_tree": "Skill tree", "multi_currency": "2+ currencies",
                    "milestone_bonuses": "Milestone bonuses", "prestige": "Prestige / NG+"},
    "Content": {"bonus_relics": "Bonus relics", "collectibles": "Collectibles", "puzzles": "Puzzles",
                "authored_ending": "Authored ending", "multiple_endings": "Multiple endings"},
    "Modes": {"coop": "Online co-op", "difficulty_modes": "Difficulty modes", "leaderboard": "Leaderboard"},
}
UPGRADE_GROUPS = {
    "Harvest": {"harvest_power": "Power", "harvest_rate": "Rate", "harvest_area": "Area",
                "reach": "Reach", "ability_power": "Abilities", "luck": "Luck / crit"},
    "Logistics": {"carry_capacity": "Carry capacity", "mobility": "Mobility",
                  "sink_throughput": "Sink throughput", "auto_actions": "Auto-actions"},
    "Economy": {"unit_value": "Value per unit", "supply_rate": "Supply rate"},
    "Automation": {"worker_count": "Worker count", "worker_stats": "Worker stats"},
    "Leash / info": {"leash_length": "Leash length", "detection": "Detection"},
}


def _games() -> pd.DataFrame:
    con = sqlite3.connect(DATA / "steam_incrementals.sqlite")
    g = pd.read_sql("SELECT appid, name, release_date, total_reviews, pct_positive, price_usd, "
                    "n_achievements, categories FROM games", con)
    con.close()
    g["steam_coop"] = g["categories"].fillna("").str.contains("Online Co-op|Online PvP|Co-op", case=False, regex=True)
    return g


def _load(path, groups) -> tuple[pd.DataFrame, list[tuple[str, str, str]]]:
    codes = pd.read_csv(path, dtype=str)
    cols = [(grp, c, label) for grp, m in groups.items() for c, label in m.items()]
    missing = {c for _, c, _ in cols} - set(codes.columns)
    if missing:
        raise ValueError(f"{path.name} lacks columns {sorted(missing)}")
    games = _games()
    df = codes.assign(appid=codes["appid"].astype(int)).merge(games, on="appid", how="left")
    if df["name"].isna().any():
        raise ValueError(f"appids not in database: {df.loc[df['name'].isna(), 'appid'].tolist()}")
    return df.sort_values("total_reviews", ascending=False).reset_index(drop=True), cols


def _heatmap(df: pd.DataFrame, cols, title: str, fname: str, split: int | None = None,
             note: str = "Hand-coded from guides and wikis, Dec 2026.") -> None:
    n_r, n_c = len(df), len(cols)
    fig = plt.figure(figsize=(1.9 + 0.34 * n_c + 2.6, 1.9 + 0.36 * n_r))
    ax = fig.add_axes([0.20, 0.06, 0.34 * n_c / (1.9 + 0.34 * n_c + 2.6) * 1.0, 0.70])
    bx = fig.add_axes([ax.get_position().x1 + 0.012, 0.06, 0.11, 0.70])
    pale = "#EEF0F3"
    for i, row in df.iterrows():
        for j, (_, c, _) in enumerate(cols):
            v = str(row[c]).strip()
            face = BLUE if v == "1" else ("white" if v == "?" else pale)
            ax.add_patch(Rectangle((j, i), 0.92, 0.88, facecolor=face, edgecolor=GRID if v == "?" else face, lw=0.8))
            if v == "?":
                ax.text(j + 0.46, i + 0.47, "?", ha="center", va="center", fontsize=8, color=MUTED)
    ax.set_xlim(0, n_c)
    ax.set_ylim(n_r, -0.1)
    ax.set_xticks(np.arange(n_c) + 0.46)
    ax.set_xticklabels([lab for _, _, lab in cols], rotation=60, ha="left", fontsize=8, color=INK)
    ax.xaxis.tick_top()
    ax.set_yticks(np.arange(n_r) + 0.44)
    ax.set_yticklabels(df["name"], fontsize=8.5, color=INK)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    # group separators and labels
    start = 0
    groups = [g for g, _, _ in cols]
    for k in range(1, n_c + 1):
        if k == n_c or groups[k] != groups[start]:
            if k < n_c:
                ax.axvline(k - 0.04, color="white", lw=3)
            ax.text((start + k) / 2 - 0.04, n_r + 0.55, groups[start], ha="center", va="top", fontsize=7.5, color=MUTED)
            start = k
    # reviews and rating panel
    y = np.arange(n_r) + 0.44
    bx.barh(y, df["total_reviews"], height=0.62, color="#9AA5B1")
    bx.set_xscale("log")
    bx.set_ylim(n_r, -0.1)
    bx.set_xlim(300 if df["total_reviews"].min() >= 300 else 5, 60000)
    if split is not None:
        for a in (ax, bx):
            a.axhline(split - 0.08, color=INK, lw=1.2, clip_on=False)
    bx.set_yticks([])
    for yy, r, p in zip(y, df["total_reviews"], df["pct_positive"]):
        bx.text(r * 1.08, yy, f"{r:,}  {p:.0f}%", va="center", fontsize=7.5, color=INK)
    bx.set_title("Reviews, % positive", fontsize=8, color=MUTED, loc="left")
    bx.tick_params(axis="x", labelsize=7, colors=MUTED)
    for s in ("top", "right", "left"):
        bx.spines[s].set_visible(False)
    bx.spines["bottom"].set_color(GRID)
    # Title sits a fixed distance above the rotated column labels, whatever the row count.
    ax.text(0, 1, title, fontsize=12, color=INK, va="bottom", ha="left", clip_on=False,
            transform=ax.transAxes + matplotlib.transforms.ScaledTranslation(-1.9, 1.55, fig.dpi_scale_trans))
    ax.text(-0.2, n_r + 1.5, "Blue = present; pale = not found in the sources read; ? = sources thin or conflicting. "
             f"{note} Reviews: Steam, 2026-12-15.",
            fontsize=7, color=MUTED, ha="left", va="top", clip_on=False,
            transform=ax.transData + matplotlib.transforms.ScaledTranslation(-1.9, 0, fig.dpi_scale_trans))
    fig.savefig(OUT / fname, dpi=160, bbox_inches="tight")
    plt.close(fig)


def _summary(df: pd.DataFrame, cols) -> pd.DataFrame:
    rows = []
    for grp, c, label in cols:
        v = df[c].astype(str).str.strip()
        yes, no = v == "1", v == "0"
        rows.append({"group": grp, "column": c, "label": label, "n_yes": int(yes.sum()), "n_no": int(no.sum()),
                     "n_unclear": int((~yes & ~no).sum()),
                     "median_reviews_yes": float(df.loc[yes, "total_reviews"].median()) if yes.any() else np.nan,
                     "median_reviews_no": float(df.loc[no, "total_reviews"].median()) if no.any() else np.nan})
    return pd.DataFrame(rows)


def _prevalence(hits: pd.DataFrame, comp: pd.DataFrame, cols) -> pd.DataFrame:
    """Share of games with each feature in the hit set vs the comparison set ("?" left out).

    Fisher exact test per column with Benjamini-Hochberg adjustment across columns."""
    rows = []
    for grp, c, label in cols:
        r = {"group": grp, "column": c, "label": label}
        for name, d in (("hit", hits), ("comp", comp)):
            v = d[c].astype(str).str.strip()
            r[f"{name}_yes"], r[f"{name}_no"] = int((v == "1").sum()), int((v == "0").sum())
            r[f"{name}_unclear"] = int(len(v) - r[f"{name}_yes"] - r[f"{name}_no"])
            known = r[f"{name}_yes"] + r[f"{name}_no"]
            r[f"{name}_share"] = r[f"{name}_yes"] / known if known else np.nan
        r["diff_pts"] = 100 * (r["hit_share"] - r["comp_share"])
        r["p_fisher"] = fisher_exact([[r["hit_yes"], r["hit_no"]], [r["comp_yes"], r["comp_no"]]])[1]
        rows.append(r)
    out = pd.DataFrame(rows)
    p = out["p_fisher"].to_numpy()
    order = np.argsort(p)
    q = p[order] * len(p) / np.arange(1, len(p) + 1)
    q = np.minimum.accumulate(q[::-1])[::-1]
    out.loc[order, "q_bh"] = np.minimum(q, 1)
    return out.sort_values("diff_pts", ascending=False).reset_index(drop=True)


def _prevalence_chart(prev: pd.DataFrame, n_hit: int, n_comp: int, fname: str, title: str) -> None:
    d = prev.iloc[::-1].reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(7.6, 0.27 * len(d) + 1.6))
    y = np.arange(len(d))
    for i, r in d.iterrows():
        ax.plot([r["comp_share"] * 100, r["hit_share"] * 100], [i, i], color=GRID, lw=2.5, zorder=1)
    ax.scatter(d["comp_share"] * 100, y, color=GRAY, s=28, zorder=2, label=f"Comparison set (n = {n_comp}, 11–109 reviews)")
    ax.scatter(d["hit_share"] * 100, y, color=BLUE, s=28, zorder=3, label=f"Hits (n = {n_hit}, 1,658–18,942 reviews)")
    ax.set_yticks(y)
    ax.set_yticklabels(d["label"], fontsize=8, color=INK)
    ax.set_xlim(-3, 103)
    ax.set_xlabel("% of games with the feature (unclear codes left out)", color=MUTED, fontsize=8.5)
    ax.tick_params(axis="x", colors=MUTED, labelsize=8)
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="x", color=GRID, lw=0.6)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.legend(loc="lower right", fontsize=7.5, frameon=False)
    ax.set_title(title, loc="left", fontsize=11, color=INK)
    fig.savefig(OUT / fname, dpi=160, bbox_inches="tight")
    plt.close(fig)


def run_matrix() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    feats, fcols = _load(LABELS / "mechanics_3d_features.csv", FEATURE_GROUPS)
    ups, ucols = _load(LABELS / "mechanics_3d_upgrades.csv", UPGRADE_GROUPS)

    # The hand-coded co-op column should agree with Steam's own categories.
    disagree = feats[(feats["coop"] == "1") != feats["steam_coop"]]
    if len(disagree):
        print("co-op code differs from Steam categories for:", disagree["name"].tolist())

    _heatmap(feats, fcols, "Which mechanics each game uses (14 popular 3D incrementals)", "feature_matrix.png")
    _heatmap(ups, ucols, "Which parameter families each game lets you upgrade", "upgrade_matrix.png")

    for df, cols, name in ((feats, fcols, "feature"), (ups, ucols, "upgrade")):
        keys = [c for _, c, _ in cols]
        df[f"n_{name}s"] = (df[keys].astype(str) == "1").sum(axis=1)
        _summary(df, cols).to_csv(OUT / f"{name}_summary.csv", index=False)
    out = feats[["name", "appid", "release_date", "total_reviews", "pct_positive", "price_usd", "n_achievements",
                 "n_features"]].merge(ups[["appid", "n_upgrades"]], on="appid")
    out.to_csv(OUT / "games.csv", index=False)

    pd.set_option("display.width", 200)
    print(out.to_string(index=False))
    for col in ("n_features", "n_upgrades"):
        rho_r, p_r = spearmanr(out[col], np.log(out["total_reviews"]))
        rho_p, p_p = spearmanr(out[col], out["pct_positive"])
        print(f"{col}: Spearman vs log reviews {rho_r:+.2f} (p={p_r:.2f}); vs % positive {rho_p:+.2f} (p={p_p:.2f})")
    print(_summary(feats, fcols).to_string(index=False))
    _compare(feats, ups, fcols, ucols)


def _compare(feats, ups, fcols, ucols) -> None:
    """Hits vs the comparison set of low-review games of the same format."""
    cf, _ = _load(LABELS / "mechanics_3d_features_comparison.csv", FEATURE_GROUPS)
    cu, _ = _load(LABELS / "mechanics_3d_upgrades_comparison.csv", UPGRADE_GROUPS)
    disagree = cf[(cf["coop"] == "1") != cf["steam_coop"]]
    if len(disagree):
        print("comparison co-op code differs from Steam categories for:", disagree["name"].tolist())

    both_f = pd.concat([feats, cf], ignore_index=True)
    both_u = pd.concat([ups, cu], ignore_index=True)
    note = "Hits (top) coded from guides, wikis and reviews; comparison set (bottom) from store text and Steam reviews, Dec 2026."
    _heatmap(both_f, fcols, f"Mechanics: {len(feats)} hits vs {len(cf)} low-review games of the same format",
             "feature_matrix_vs_comparison.png", split=len(feats), note=note)
    _heatmap(both_u, ucols, f"Upgrade families: {len(ups)} hits vs {len(cu)} low-review games",
             "upgrade_matrix_vs_comparison.png", split=len(ups), note=note)

    pf, pu = _prevalence(feats, cf, fcols), _prevalence(ups, cu, ucols)
    pf.to_csv(OUT / "feature_prevalence_vs_comparison.csv", index=False)
    pu.to_csv(OUT / "upgrade_prevalence_vs_comparison.csv", index=False)
    _prevalence_chart(pf, len(feats), len(cf), "feature_prevalence_vs_comparison.png",
                      "How common each mechanic is: hits vs low-review games")
    _prevalence_chart(pu, len(ups), len(cu), "upgrade_prevalence_vs_comparison.png",
                      "How common each upgrade family is: hits vs low-review games")

    fk, uk = [c for _, c, _ in fcols], [c for _, c, _ in ucols]
    counts = pd.DataFrame({
        "set": ["hit"] * len(feats) + ["comparison"] * len(cf),
        "name": list(feats["name"]) + list(cf["name"]),
        "total_reviews": list(feats["total_reviews"]) + list(cf["total_reviews"]),
        "n_features": list((feats[fk].astype(str) == "1").sum(axis=1)) + list((cf[fk].astype(str) == "1").sum(axis=1)),
        "n_feature_unclear": list((feats[fk].astype(str) == "?").sum(axis=1)) + list((cf[fk].astype(str) == "?").sum(axis=1)),
        "n_upgrades": list((ups.set_index("appid").loc[feats["appid"], uk].astype(str) == "1").sum(axis=1))
                      + list((cu.set_index("appid").loc[cf["appid"], uk].astype(str) == "1").sum(axis=1)),
    })
    counts.to_csv(OUT / "games_vs_comparison.csv", index=False)
    print("\nHits vs comparison set")
    for col in ("n_features", "n_feature_unclear", "n_upgrades"):
        a, b = counts.loc[counts.set == "hit", col], counts.loc[counts.set == "comparison", col]
        print(f"{col}: hits median {a.median():.1f} (mean {a.mean():.1f}); comparison median {b.median():.1f} "
              f"(mean {b.mean():.1f}); Mann-Whitney p = {mannwhitneyu(a, b).pvalue:.3f}")
    cols = ["label", "hit_yes", "hit_no", "hit_unclear", "comp_yes", "comp_no", "comp_unclear", "diff_pts", "p_fisher", "q_bh"]
    print(pf[cols].round(3).to_string(index=False))
    print(pu[cols].round(3).to_string(index=False))

    # Same comparison when both sets are coded from store text only.
    so = pd.read_csv(LABELS / "mechanics_3d_features_storeonly.csv", dtype=str)
    so_hit, so_comp = so[so["appid"].astype(int).isin(feats["appid"])], so[so["appid"].astype(int).isin(cf["appid"])]
    if len(so_hit) != len(feats) or len(so_comp) != len(cf):
        raise ValueError("store-only codes do not cover every game")
    ps = _prevalence(so_hit, so_comp, fcols)
    ps.to_csv(OUT / "feature_prevalence_storeonly.csv", index=False)
    _prevalence_chart(ps, len(so_hit), len(so_comp), "feature_prevalence_storeonly.png",
                      "Same comparison, both sets coded from store text only")
    a, b = (so_hit[fk] == "1").sum(axis=1), (so_comp[fk] == "1").sum(axis=1)
    print(f"\nStore text only: n_features hits median {a.median():.1f} (mean {a.mean():.1f}); comparison median "
          f"{b.median():.1f} (mean {b.mean():.1f}); Mann-Whitney p = {mannwhitneyu(a, b).pvalue:.3f}")
    print(ps[cols].round(3).to_string(index=False))
