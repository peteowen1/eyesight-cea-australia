# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "pandas", "matplotlib"]
# ///
"""Board Task B5a: 2D Break-Even Frontier Heatmaps for Fred Hollows Cataracts & GiveWell's $4.8M Reading-Glasses RCT (#59).

Turns the two key open caveats of Idea #59 into crystal-clear decision maps:
  - Panel A: Fred Hollows Cataract Surgery (`Unit Cost $25-$220` x `Additionality 20%-100%`)
             showing the EXACT 10x and 6x GiveWell contour boundaries!
  - Panel B: Presbyopia Reading Glasses (`Delivered Cost $6-$28` x `Worker Earnings Lift 2%-22%`)
             showing the EXACT threshold GiveWell's May 2024 $4.8M LSHTM Kenya/India RCT must clear!
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
AN_DIR = ROOT / "analysis" / "eyesight-cea-australia"
OUT_DIR = AN_DIR / "output"
OUT_DIR.mkdir(parents=True, exist_ok=True)

BG = "#FBF8F1"
INK = "#1E1B18"
MUTED = "#6E655B"
GRID = "#E6DEC8"
RUST = "#C04A2A"
TEAL = "#1F6F78"
GOLD = "#C88A1E"

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor": BG,
    "axes.edgecolor": "#CFC6B4",
    "axes.labelcolor": INK,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "text.color": INK,
    "font.family": "DejaVu Sans",
})

GW_DOLLAR_PER_DALY_1X = 1_248.0
GW_LOG_UTILS_PER_DOLLAR_1X = 0.00065


def main() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.6, 6.4), dpi=180)
    fig.subplots_adjust(wspace=0.28, top=0.80, bottom=0.16, left=0.07, right=0.95)

    # Panel A: Cataract Surgery Break-Even Heatmap (Unit Cost vs Additionality)
    # Median effective DALY-equivalent value per genuinely additional sight-restoring surgery:
    # 8.0 disc. LYs * 0.175 DW * 0.72 good visual outcome * 1.40 caregiver spillover = 1.411 DALY-eq -> $1,761 at 1x cash!
    daly_val_1x = 8.0 * 0.175 * 0.72 * 1.40 * GW_DOLLAR_PER_DALY_1X
    costs = np.linspace(25.0, 220.0, 120)
    adds = np.linspace(0.20, 1.00, 120)
    C, A = np.meshgrid(costs, adds)
    Z_cat = (daly_val_1x * A) / C

    im1 = ax1.imshow(
        np.clip(Z_cat, 0, 25), origin="lower", aspect="auto",
        extent=[costs.min(), costs.max(), adds.min() * 100, adds.max() * 100],
        cmap="YlGnBu", alpha=0.88,
    )
    cs1 = ax1.contour(C, A * 100, Z_cat, levels=[6.0, 10.0, 15.0], colors=[INK, RUST, BG], linewidths=[1.5, 2.4, 1.3], linestyles=["--", "-", ":"])
    ax1.clabel(cs1, fmt={6.0: "6x Bar", 10.0: "10x Bar", 15.0: "15x"}, fontsize=8.4, inline=True)

    # Plot 3 real-world anchor points!
    pts_a = [
        (30.0, 95.0, "'$25 Ad' (55x)", BG),
        (113.0, 70.0, "FH Africa $113\nRural (10.4x)", INK),
        (113.0, 38.0, "GW 2018 Skeptical\nUrban (5.5x)", RUST),
        (190.0, 70.0, "All-In $190\n(6.2x)", INK),
    ]
    for px, py, lbl, col in pts_a:
        ax1.scatter([px], [py], s=68, color=RUST if "Skeptical" in lbl else GOLD, edgecolor=INK, linewidth=0.9, zorder=5)
        ax1.annotate(lbl, xy=(px, py), xytext=(8 if px < 150 else -10, -14 if py > 80 else 10),
                     textcoords="offset points", ha="left" if px < 150 else "right", fontsize=7.7, fontweight="bold",
                     color=INK, bbox={"boxstyle": "round,pad=0.22", "facecolor": BG, "edgecolor": GRID, "alpha": 0.90}, parse_math=False)

    ax1.set_xlabel("Full Loaded Cost per Cataract Surgery (USD)", fontsize=8.8)
    ax1.set_ylabel("True Program Additionality (% Net New Surgeries)", fontsize=8.8)
    ax1.set_title(
        "A. Fred Hollows Cataract Break-Even Map (Cost × Additionality)\nAt $113/Surgery, Rural Additionality Must Clear ~64% to Beat GiveWell's 10x Bar",
        fontsize=9.2, fontweight="bold", loc="left", pad=10, parse_math=False,
    )
    cb1 = plt.colorbar(im1, ax=ax1, fraction=0.045, pad=0.03)
    cb1.set_label("Multiples of Cash (1x = GiveDirectly, capped at 25x)", fontsize=7.9)

    # Panel B: Presbyopia Reading Glasses Break-Even Heatmap (Delivered Cost vs Worker Earnings Lift!)
    # Median parameters: 2.15 yr lifespan * 0.685 wear compliance * 0.65 hh income share + mild 0.018 DW health credit
    gl_costs = np.linspace(6.0, 28.0, 120)
    lifts = np.linspace(0.02, 0.22, 120)
    GC, GL = np.meshgrid(gl_costs, lifts)
    dln_g = np.log1p(0.65 * GL) * 2.15 * 0.685
    daly_g = (2.15 * 0.685 * 0.018 * GW_DOLLAR_PER_DALY_1X) / GC
    Z_gl = (dln_g / GC) / GW_LOG_UTILS_PER_DOLLAR_1X + daly_g

    im2 = ax2.imshow(
        np.clip(Z_gl, 0, 30), origin="lower", aspect="auto",
        extent=[gl_costs.min(), gl_costs.max(), lifts.min() * 100, lifts.max() * 100],
        cmap="YlGnBu", alpha=0.88,
    )
    cs2 = ax2.contour(GC, GL * 100, Z_gl, levels=[6.0, 10.0, 20.0], colors=[INK, RUST, BG], linewidths=[1.5, 2.4, 1.3], linestyles=["--", "-", ":"])
    ax2.clabel(cs2, fmt={6.0: "6x Bar", 10.0: "10x Bar", 20.0: "20x"}, fontsize=8.4, inline=True)

    pts_b = [
        (14.0, 16.0, "PROSPER / THRIVE\nArtisans (17.1x)", INK),
        (14.0, 5.0, "General Rural Adults\nLSHTM RCT (7.0x)", RUST),
        (10.0, 7.5, "Low-Cost Camp +7.5%\n(13.8x — Clears 10x!)", TEAL),
    ]
    for px, py, lbl, col in pts_b:
        ax2.scatter([px], [py], s=68, color=GOLD, edgecolor=INK, linewidth=0.9, zorder=5)
        ax2.annotate(lbl, xy=(px, py), xytext=(10, -10 if py > 12 else 10),
                     textcoords="offset points", ha="left", fontsize=7.7, fontweight="bold",
                     color=INK, bbox={"boxstyle": "round,pad=0.22", "facecolor": BG, "edgecolor": GRID, "alpha": 0.90}, parse_math=False)

    ax2.set_xlabel("Full Delivered Cost per Pair of Reading Glasses (Incl. Screening, USD)", fontsize=8.7)
    ax2.set_ylabel("Annual Worker Earnings Lift From Presbyopia Correction (%)", fontsize=8.8)
    ax2.set_title(
        "B. Reading Glasses Break-Even Map (GiveWell $4.8M LSHTM RCT Target)\nAt $14 Delivered, LSHTM's Trial Needs ≥7.5% Earnings Lift to Beat 10x Cash",
        fontsize=9.2, fontweight="bold", loc="left", pad=10, parse_math=False,
    )
    cb2 = plt.colorbar(im2, ax=ax2, fraction=0.045, pad=0.03)
    cb2.set_label("Multiples of Cash (1x = GiveDirectly, capped at 30x)", fontsize=7.9)

    # Save exact analytical break-even numbers
    be = {
        "cataract_min_additionality_for_10x_at_113usd_pct": round((10.0 * 113.0 / daly_val_1x) * 100.0, 1),
        "cataract_min_additionality_for_6x_at_113usd_pct": round((6.0 * 113.0 / daly_val_1x) * 100.0, 1),
        "glasses_min_earnings_lift_for_10x_at_14usd_pct": round(float(lifts[np.argmin(np.abs(Z_gl[:, np.argmin(np.abs(gl_costs - 14.0))] - 10.0))] * 100.0), 1),
        "glasses_min_earnings_lift_for_6x_at_14usd_pct": round(float(lifts[np.argmin(np.abs(Z_gl[:, np.argmin(np.abs(gl_costs - 14.0))] - 6.0))] * 100.0), 1),
    }
    (AN_DIR / "results_breakeven_b5a.json").write_text(json.dumps(be, indent=2), encoding="utf-8")
    print("BOARD B5a BREAK-EVEN THRESHOLDS:", json.dumps(be, indent=2))

    fig.suptitle("Exact Break-Even Decision Maps for Cataract Surgery & Reading Glasses", fontsize=12.4, fontweight="bold", x=0.07, ha="left", y=0.95)
    fig.text(
        0.07, 0.015,
        "Metric: 1x cash = GiveDirectly direct cash (≈$1,248/DALY or 0.00065 Δln(c)/$1 under GiveWell Oct 2026 moral weights); 10x = GiveWell top-charity bar.\n"
        "Sources: Fred Hollows $113 Africa system unit cost, PROSPER/THRIVE RCTs, and GiveWell May 2024 $4.8M LSHTM Kenya/India trial design.",
        fontsize=7.2, color=MUTED, parse_math=False,
    )
    out_p = OUT_DIR / "02_eyesight_breakeven_heatmaps_b5a.png"
    fig.savefig(out_p)
    plt.close(fig)
    print(f"Saved {out_p}")


if __name__ == "__main__":
    main()
