#!/usr/bin/env python3
"""
Weekly KPI calculator for SOP §6.4 — color-codes the 8 KPIs and emits a
deload/progression recommendation for next week.

Source of truth: ~/.claude/skills/fat-loss-coach/references/progress_tracking.md

Usage:
    python weekly_kpi_calculator.py --input week_data.json --pretty

Input JSON format (week_data.json):
{
  "week_number": 4,
  "weight_ema_start_kg": 79.5,
  "weight_ema_end_kg": 78.9,
  "HRV_7d_mean_ms": 44.1,
  "HRV_28d_baseline_ms": 45.8,
  "HRV_SD_7d_ms": 4.2,
  "RHR_7d_mean_bpm": 55,
  "RHR_28d_baseline_bpm": 53,
  "ACWR_end_of_week": 1.18,
  "total_TSS": 380,
  "planned_TSS": 400,
  "deep_sleep_7d_mean_min": 62,
  "protein_hit_days": 6,
  "performance_proxy_direction": "stable",
  "_comment": "performance_proxy_direction in {'improving','stable','declining'}"
}
"""
from __future__ import annotations

import argparse
import json
import sys
from typing import Optional


def color(value: float, green_range: tuple, yellow_range: tuple, lower_is_worse: bool = False) -> str:
    """Return 'green', 'yellow', or 'red' based on which band the value falls into."""
    g_lo, g_hi = green_range
    y_lo, y_hi = yellow_range
    if g_lo <= value <= g_hi:
        return "green"
    if y_lo <= value <= y_hi:
        return "yellow"
    return "red"


def evaluate(d: dict) -> dict:
    results = {}

    # KPI 1: Weight EMA %BW/wk (negative = loss)
    bw_pct_per_week = -(d["weight_ema_end_kg"] - d["weight_ema_start_kg"]) / d["weight_ema_start_kg"] * 100
    if 0.5 <= bw_pct_per_week <= 1.0:
        c = "green"
    elif (0.3 <= bw_pct_per_week < 0.5) or (1.0 < bw_pct_per_week <= 1.5):
        c = "yellow"
    else:
        c = "red"
    results["weight_ema"] = {"value": round(bw_pct_per_week, 2), "unit": "%BW/wk", "color": c,
                              "target": "0.5–1.0%↓ (Helms 2014)"}

    # KPI 2: HRV 7d mean vs baseline
    hrv_delta_sd = (d["HRV_7d_mean_ms"] - d["HRV_28d_baseline_ms"]) / d["HRV_SD_7d_ms"]
    if abs(hrv_delta_sd) <= 0.5:
        c = "green"
    elif -1.0 <= hrv_delta_sd < -0.5:
        c = "yellow"
    else:
        c = "red"
    results["HRV"] = {"value": round(hrv_delta_sd, 2), "unit": "σ vs baseline", "color": c,
                       "target": "within ±0.5σ"}

    # KPI 3: RHR 7d mean vs baseline
    rhr_delta = d["RHR_7d_mean_bpm"] - d["RHR_28d_baseline_bpm"]
    if rhr_delta <= 2:
        c = "green"
    elif 3 <= rhr_delta <= 4:
        c = "yellow"
    else:
        c = "red"
    results["RHR"] = {"value": rhr_delta, "unit": "bpm vs baseline", "color": c,
                      "target": "≤+2 bpm"}

    # KPI 4: ACWR
    acwr = d["ACWR_end_of_week"]
    if 0.8 <= acwr <= 1.3:
        c = "green"
    elif (0.6 <= acwr < 0.8) or (1.3 < acwr <= 1.5):
        c = "yellow"
    else:
        c = "red"
    results["ACWR"] = {"value": acwr, "unit": "ratio", "color": c, "target": "0.8–1.3 (Gabbett 2016)"}

    # KPI 5: TSS deviation from plan
    if d["planned_TSS"] > 0:
        tss_dev_pct = abs(d["total_TSS"] - d["planned_TSS"]) / d["planned_TSS"] * 100
    else:
        tss_dev_pct = 0
    if tss_dev_pct <= 15:
        c = "green"
    elif tss_dev_pct <= 30:
        c = "yellow"
    else:
        c = "red"
    results["TSS_adherence"] = {"value": round(tss_dev_pct, 1), "unit": "% deviation from plan", "color": c,
                                  "target": "within ±15%"}

    # KPI 6: Deep sleep 7d mean
    deep = d["deep_sleep_7d_mean_min"]
    if deep >= 60:
        c = "green"
    elif 45 <= deep < 60:
        c = "yellow"
    else:
        c = "red"
    results["deep_sleep"] = {"value": deep, "unit": "min/night avg", "color": c, "target": "≥60 min"}

    # KPI 7: Protein hit rate
    protein_pct = d["protein_hit_days"] / 7 * 100
    if protein_pct >= 90:
        c = "green"
    elif 70 <= protein_pct < 90:
        c = "yellow"
    else:
        c = "red"
    results["protein_hit_rate"] = {"value": round(protein_pct, 0), "unit": "% of days ≥1.8 g/kg",
                                     "color": c, "target": "≥90%"}

    # KPI 8: Performance proxy direction
    direction = d.get("performance_proxy_direction", "stable").lower()
    color_map = {"improving": "green", "stable": "yellow", "declining": "red"}
    results["performance"] = {"value": direction, "unit": "vs prior week", "color": color_map.get(direction, "yellow"),
                               "target": "improving or stable"}

    # Aggregate
    red_count = sum(1 for kpi in results.values() if kpi["color"] == "red")
    yellow_count = sum(1 for kpi in results.values() if kpi["color"] == "yellow")
    green_count = sum(1 for kpi in results.values() if kpi["color"] == "green")

    if red_count >= 2:
        next_week = "DELOAD"
        rationale = f"{red_count} KPIs red → mandatory deload (40-50% volume cut, all Z2). SOP §7.7 rule MANDATORY_DELOAD_ON_RED."
    elif yellow_count >= 4:
        next_week = "MAINTAIN"
        rationale = f"{yellow_count} KPIs yellow → maintenance load, no progression. SOP §6.4."
    elif yellow_count <= 1:
        next_week = "PROGRESS"
        rationale = "All clear → +5% TSS progression authorized. SOP §6.4."
    else:
        next_week = "MAINTAIN"
        rationale = f"{yellow_count}Y/{red_count}R → hold current load. SOP §6.4."

    return {
        "week_number": d.get("week_number"),
        "summary": {"green": green_count, "yellow": yellow_count, "red": red_count},
        "kpis": results,
        "next_week_directive": next_week,
        "next_week_rationale": rationale,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", "-i", required=True, help="Path to weekly data JSON")
    p.add_argument("--pretty", "-p", action="store_true")
    args = p.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        raw = json.load(f)
    raw = {k: v for k, v in raw.items() if not k.startswith("_")}

    out = evaluate(raw)
    if args.pretty:
        print(json.dumps(out, indent=2, ensure_ascii=False))
    else:
        print(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    main()
