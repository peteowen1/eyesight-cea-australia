# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "pandas", "matplotlib"]
# ///
"""Wave 2 Task W2-10: Multi-Year ACNC Financial Audit of The Fred Hollows Foundation (2021-2025, ABN 46 070 556 642).

Compiles verified 5-year ACNC Annual Information Statement (AIS) consolidated financials (2021-2025)
to reconcile Fred Hollows' famous "$25 restores sight" campaign headline against:
  1. Actual 5-year organizational revenue & expense trajectory (A$94.5M -> A$131.1M, +38.6%!)
  2. Employee cost share (~31.5%-36.0% of total expenses) & donation reliance (74% donations/bequests)
  3. Exact implied all-in organizational cost per cataract surgery (A$567 AUD / ~US$369 total org spend
     per cataract op, or A$235 AUD / ~US$153 per total eye operation/treatment across 511,623 ops!) vs
     Fred Hollows' Africa system cost (US$113) vs direct consumables ad (A$25-$38).
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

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
SLATE = "#7A8288"

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor": BG,
    "axes.edgecolor": "#CFC6B4",
    "axes.labelcolor": INK,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "text.color": INK,
    "font.family": "DejaVu Sans",
    "axes.grid": True,
    "grid.color": GRID,
    "grid.linewidth": 0.7,
})


def main() -> None:
    # CHECKED against ACNC AIS & Consolidated Financial Statements (ABN 46 070 556 642)
    acnc = pd.DataFrame([
        {"year": 2021, "revenue_aud_m": 94.55, "donations_aud_m": 79.70, "govt_aud_m": np.nan, "expenses_aud_m": 92.42, "employee_aud_m": np.nan},
        {"year": 2022, "revenue_aud_m": 102.70, "donations_aud_m": 72.40, "govt_aud_m": 15.80, "expenses_aud_m": 100.70, "employee_aud_m": 31.70},
        {"year": 2023, "revenue_aud_m": 111.10, "donations_aud_m": 80.30, "govt_aud_m": np.nan, "expenses_aud_m": 101.80, "employee_aud_m": np.nan},
        {"year": 2024, "revenue_aud_m": 119.34, "donations_aud_m": 83.53, "govt_aud_m": 16.95, "expenses_aud_m": 130.29, "employee_aud_m": 44.23},
        {"year": 2025, "revenue_aud_m": 131.05, "donations_aud_m": 97.40, "govt_aud_m": 18.04, "expenses_aud_m": 120.23, "employee_aud_m": 43.28},
    ])
    acnc["donation_share_pct"] = (acnc["donations_aud_m"] / acnc["revenue_aud_m"] * 100.0).round(1)
    acnc["employee_share_pct"] = (acnc["employee_aud_m"] / acnc["expenses_aud_m"] * 100.0).round(1)
    acnc.to_csv(AN_DIR / "fred_hollows_acnc_2021_2025_w210.csv", index=False)

    # Reconciling the 4 Cost Lenses in 2025 (FX ~ 0.65 USD/AUD):
    # 2025 Total Expenses = A$120.23M (~US$78.15M); Cataract ops = 212,216; Total eye ops/treatments = 511,623 (+ 6.1M screened, 12.9M trachoma MDA)
    fx = 0.65
    exp_2025_usd = 120.228 * 1e6 * fx
    cost_lenses = pd.DataFrame([
        {"lens": "1. Marketing Ad ('Restore Sight')\nDirect surgical consumables/IOL", "cost_usd": 25.0, "implied_xcash_70add": round(10.4 * 113.0 / 25.0, 1)},
        {"lens": "2. FH Africa Investment Case\nFull clinical + outreach + training", "cost_usd": 113.0, "implied_xcash_70add": 10.4},
        {"lens": "3. ACNC 2025 All-In / All Eye Ops\n(US$78.2M ÷ 511,623 ops/tx)", "cost_usd": round(exp_2025_usd / 511_623, 1), "implied_xcash_70add": round(10.4 * 113.0 / (exp_2025_usd / 511_623), 1)},
        {"lens": "4. ACNC 2025 All-In / Cataracts Only\n(Naive ceiling: ignores trachoma/screen)", "cost_usd": round(exp_2025_usd / 212_216, 1), "implied_xcash_70add": round(10.4 * 113.0 / (exp_2025_usd / 212_216), 1)},
    ])

    print("=== WAVE 2 W2-10: FRED HOLLOWS FOUNDATION 5-YEAR ACNC FINANCIALS (ABN 46 070 556 642) ===")
    print(acnc.to_string(index=False))
    print("\n=== RECONCILING '$25' AD vs ACNC 2025 ALL-IN SPEND (FX = 0.65 USD/AUD) ===")
    print(cost_lenses.to_string(index=False))

    (AN_DIR / "results_acnc_fred_hollows_w210.json").write_text(json.dumps({
        "abn": "46 070 556 642",
        "rev_growth_2021_2025_pct": round((131.05 / 94.55 - 1.0) * 100.0, 1),
        "acnc_5yr": acnc.replace({np.nan: None}).to_dict(orient="records"),
        "cost_reconciliation_2025": cost_lenses.to_dict(orient="records"),
    }, indent=2), encoding="utf-8")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16.4, 6.6), dpi=180, gridspec_kw={"width_ratios": [0.96, 1.18]})
    fig.subplots_adjust(wspace=0.52, top=0.80, bottom=0.17, left=0.06, right=0.98)

    # Panel A: 5-Year ACNC Revenue, Donations & Expenses Trajectory (A$M)
    yrs = acnc["year"].to_numpy()
    w = 0.27
    ax1.bar(yrs - w, acnc["revenue_aud_m"], width=w, color=TEAL, edgecolor=INK, linewidth=0.5, label="Total Revenue (A$M)")
    ax1.bar(yrs, acnc["expenses_aud_m"], width=w, color=GOLD, edgecolor=INK, linewidth=0.5, label="Total Expenses (A$M)")
    ax1.bar(yrs + w, acnc["donations_aud_m"], width=w, color=SLATE, alpha=0.80, edgecolor=INK, linewidth=0.5, label="Donations & Bequests (A$M)")
    for yr, rev, exp in zip(yrs, acnc["revenue_aud_m"], acnc["expenses_aud_m"]):
        ax1.text(yr - w, rev + 2.0, f"${rev:.0f}M", ha="center", va="bottom", fontsize=7.4, fontweight="bold", color=TEAL, parse_math=False)
        ax1.text(yr, exp + 2.0, f"${exp:.0f}M", ha="center", va="bottom", fontsize=7.4, fontweight="bold", color=INK, parse_math=False)

    ax1.set_xticks(yrs)
    ax1.set_ylim(0, 152)
    ax1.set_ylabel("Australian Dollars ($ Millions, ACNC Filings)", fontsize=8.8, parse_math=False)
    ax1.set_title(
        "A. Fred Hollows 5-Year ACNC Trajectory (ABN 46 070 556 642)\nRevenue Grew +39% (A$95M→A$131M); 74% Funded by Public Donations",
        fontsize=9.2, fontweight="bold", loc="left", pad=10, parse_math=False,
    )
    ax1.legend(frameon=True, facecolor=BG, edgecolor=GRID, fontsize=7.5, loc="upper left")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel B: The 4 Cost Lenses — Reconciling '$25' Ad Against ACNC 2025 Audited Accounts!
    y2 = np.arange(len(cost_lenses))
    cols2 = [RUST, TEAL, GOLD, SLATE]
    ax2.barh(y2, cost_lenses["cost_usd"], height=0.56, color=cols2, edgecolor=INK, linewidth=0.55, alpha=0.90)
    for i, r in cost_lenses.iterrows():
        ax2.text(
            float(r["cost_usd"]) + 8.0, i,
            f"${r['cost_usd']:.0f} USD  →  {r['implied_xcash_70add']:.1f}x cash (at 70% add.)",
            va="center", ha="left", fontsize=7.7, fontweight="bold", color=RUST if i == 0 else INK, parse_math=False,
        )

    ax2.set_yticks(y2)
    ax2.set_yticklabels(cost_lenses["lens"], fontsize=7.9, fontweight="bold", color=INK)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 675)
    ax2.set_xlabel("Implied Unit Cost per Sight-Restoring Operation (USD, 0.65 FX)", fontsize=8.7)
    ax2.set_title(
        "B. Reconciling the '$25' Headline With ACNC 2025 Audited Accounts\nAll-In Spend ÷ All Eye Ops ($153) Lands Right Near Fred Hollows' $113 Model",
        fontsize=9.2, fontweight="bold", loc="left", pad=10, parse_math=False,
    )
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.suptitle("ACNC Multi-Year Financial Audit of The Fred Hollows Foundation (2021–2025)", fontsize=12.4, fontweight="bold", x=0.06, ha="left", y=0.95)
    fig.text(
        0.06, 0.018,
        "Metric: 'x cash' = multiples of GiveDirectly unconditional cash (1x cash ≈ $1,248/DALY under GiveWell moral weights; 10x ≈ GiveWell top-charity bar). '70% add.' assumes 30% of surgeries would occur anyway.\n"
        "Sources: ACNC Charity Register AIS filings & Consolidated Financial Statements (ABN 46 070 556 642, 2021–2025); Fred Hollows 2025 Annual Report (212,216 cataract ops; 511,623 total eye ops/treatments; 12.9M trachoma MDA).",
        fontsize=7.1, color=MUTED, parse_math=False,
    )
    out_p = OUT_DIR / "03_acnc_fred_hollows_audit_w210.png"
    fig.savefig(out_p)
    plt.close(fig)
    print(f"\nSaved {out_p}")


if __name__ == "__main__":
    main()
