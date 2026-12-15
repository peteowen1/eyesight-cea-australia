import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AN = ROOT / "analysis" / "eyesight-cea-australia"


def test_breakeven_and_acnc_scripts_reproduce_cleanly():
    for script in ("02_breakeven_heatmaps_b5a.py", "03_acnc_multiyear_fred_hollows_w210.py"):
        subprocess.run(
            [sys.executable, str(AN / script)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
    acnc = json.loads((AN / "results_acnc_fred_hollows_w210.json").read_text(encoding="utf-8"))
    assert acnc["abn"] == "46 070 556 642"
    assert acnc["rev_growth_2021_2025_pct"] == 38.6
    assert acnc["acnc_5yr"][-1]["revenue_aud_m"] == 131.05
    assert acnc["cost_reconciliation_2025"][0]["implied_xcash_70add"] == 47.0
    for png in (
        "01_fred_hollows_and_eyeglasses_cea.png",
        "02_eyesight_breakeven_heatmaps_b5a.png",
        "03_acnc_fred_hollows_audit_w210.png",
    ):
        assert (AN / "output" / png).exists(), f"Missing {png}"


def test_eyesight_monte_carlo_invariants():
    d = json.loads((AN / "results_eyesight_cea_59.json").read_text(encoding="utf-8"))
    by_label = {s["scenario"]: s for s in d["cea_scenarios"]}
    africa = [s for k, s in by_label.items() if "70% Add" in k and "$113" in k][0]
    glasses = [s for k, s in by_label.items() if "Targeted" in k][0]
    assert round(float(africa["xcash_med"]), 1) == 10.4
    assert round(float(glasses["xcash_med"]), 1) == 17.1
    ssa = [r for r in d["who_ecsc_by_tier"] if r["group"] == "Sub-Saharan Africa"][0]
    assert ssa["ecsc_median_pct"] == 19.0
