# Does $25 Really Restore Sight? Auditing Fred Hollows Cataracts & $5 Reading Glasses

An independent Australian quantitative audit of **The Fred Hollows Foundation's cataract surgery** (5-year ACNC filings `2021-2025`, ABN `46 070 556 642`: `A$131.05M` 2025 revenue, `+38.6%` 5-year growth, `212,216` cataract operations; `US$25-$38` ad consumables vs `US$113` full Africa health-system unit cost) and **`$5` presbyopia reading glasses** (`PROSPER / THRIVE` RCTs & GiveWell's `$4.8M` LSHTM Kenya/India trial), grounded in **live WHO Global Health Observatory (`CATARACTSURGICALEFFECTIVE` & `CATARACTSURGICAL`)** coverage data and calibrated to GiveWell's Oct 2026 `xCash` benchmark (`10,000` Monte Carlo draws).

Companion repo to [`charity-ce-uncertainty`](https://github.com/peteowen1/charity-ce-uncertainty), [`givewell-lookback-audit`](https://github.com/peteowen1/givewell-lookback-audit), and [`famine-early-warning-audit`](https://github.com/peteowen1/famine-early-warning-audit).

> **How to read `xCash` (multiples of cash):** GiveWell benchmarks every charity against **GiveDirectly** unconditional cash transfers to families in extreme poverty (`1x cash`). Under GiveWell's Oct 2026 moral weights, `1x cash` corresponds to **~US$1,248 per DALY-equivalent** (or `0.00065` household `Δln(c)` per dollar), so GiveWell's `10x cash` top-charity bar corresponds to **~US$125 per DALY-equivalent**. "70% additionality" assumes 30% of surgeries would eventually happen anyway without the charity.

---

## Key Verified Findings

### 1. Live WHO Cataract Coverage & Quality Gap (`who_cataract_ecsc_countries.csv`)
Even with Fred Hollows, Seva, and Sightsavers active across Africa, **Sub-Saharan Africa's median Effective Cataract Surgical Coverage (`eCSC`, adults 50+) is only `19.0%`** (`Guinea-Bissau 4%`, `Nigeria 8%`, `Sierra Leone 11%`, `Gambia 19%`), with a **`13.0 pp` quality gap** between raw surgeries (`33%` `CSC`) and good-vision outcomes (`19%` `eCSC`).

### 2. Monte Carlo Cost-Effectiveness Audit (`10,000` Draws, Oct 2026 `xCash`)

| Scenario | Delivered Cost | Median `xCash` (P10-P90) | `P(>= 10x)` | `P(>= 6x)` |
|---|---|---:|---:|---:|
| Cataract - Ad consumables only (`100%` additionality) | `US$25-$38` | `55.3x` (`39.6-75.5x`) | `100.0%` | `100.0%` |
| **Cataract - Fred Hollows Africa System (`70%` rural add.)** | **`US$90-$145`** (`$113` mid) | **`10.4x`** (`7.3-14.6x`) | **`55.2%`** | **`97.8%`** |
| Cataract - All-in loaded org spend (`70%` rural add.) | `US$165-$220` | `6.2x` (`4.4-8.8x`) | `3.2%` | `56.0%` |
| Cataract - Fred Hollows Africa (`38%` skeptical urban add.) | `US$90-$145` | `5.5x` (`3.7-8.1x`) | `2.0%` | `39.4%` |
| **Reading Glasses - Targeted manual workers (`PROSPER/THRIVE`)** | **`US$8-$22`** deliv. | **`17.1x`** (`10.7-27.3x`) | **`92.9%`** | **`99.8%`** |
| Reading Glasses - General rural adults (LSHTM RCT test) | `US$8-$22` deliv. | `7.0x` (`4.3-11.4x`) | `17.7%` | `65.3%` |

![Fred Hollows cataract surgery vs reading glasses Monte Carlo CEA](analysis/eyesight-cea-australia/output/01_fred_hollows_and_eyeglasses_cea.png)

### 3. Five-Year ACNC Financial Reconciliation (`2021-2025`, `fred_hollows_acnc_2021_2025_w210.csv`)
Reconciling The Fred Hollows Foundation's ACNC Annual Information Statements (`A$94.55M` in 2021 -> `A$131.05M` in 2025, `74.3%` donations, `36.0%` employee expense share) across four cost lenses at `70%` rural additionality:
1. **Marketing ad consumables (`US$25`):** `47.0x` cash.
2. **Africa Investment Case full clinical + outreach + training (`US$113`):** **`10.4x` cash**.
3. **ACNC 2025 all-in / all eye ops & treatments (`US$152.7`):** `7.7x` cash.
4. **ACNC 2025 all-in / cataracts only naive ceiling (`US$368.2`):** `3.2x` cash.

![Break-even cost vs additionality heatmaps](analysis/eyesight-cea-australia/output/02_eyesight_breakeven_heatmaps_b5a.png)

![Fred Hollows 5-year ACNC audit](analysis/eyesight-cea-australia/output/03_acnc_fred_hollows_audit_w210.png)

---

## Reproducing Locally

Requires Python 3.10+ with `numpy`, `pandas`, `matplotlib`, and `pytest`.

```bash
# Run automated reproducibility checks
python -m pytest tests/ -v

# Re-run individual scripts from the repo root
python analysis/eyesight-cea-australia/01_fred_hollows_and_eyeglasses_cea.py
python analysis/eyesight-cea-australia/02_breakeven_heatmaps_b5a.py
python analysis/eyesight-cea-australia/03_acnc_multiyear_fred_hollows_w210.py
```

## License

MIT (see [`LICENSE`](LICENSE)). Underlying WHO Global Health Observatory and Australian Charities and Not-for-profits Commission (ACNC) datasets remain subject to their respective open licences.
