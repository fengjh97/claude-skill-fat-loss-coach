#!/usr/bin/env python3
"""
Deterministic implementation of SOP §5.2 daily training-intensity decision tree.

Source of truth: ~/.claude/skills/fat-loss-coach/references/sop_full.md §5.2
                 (rule IDs DAILY_INTENSITY_REST, _LIGHT, _MODERATE, _GREEN_LIGHT,
                  POST_GREEN_LIGHT_RECOVERY_GATE, SLEEP_DEBT_OVERRIDE,
                  SKIN_TEMP_ILLNESS_PRE_FLAG, DATA_COMPLETENESS_FALLBACK)

Usage:
    # From a JSON file
    python compute_decision_tier.py --input morning.json

    # From stdin
    cat morning.json | python compute_decision_tier.py

    # With explicit pretty-print
    python compute_decision_tier.py --input morning.json --pretty

The script never reads the markdown SOP; the rules are encoded here so that
Claude can call it deterministically.  When SOP §5.2 changes, update this file
AND keep the rule_id strings in sync so the user can grep both.
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, field
from typing import Optional


REQUIRED_FIELDS = [
    "HRV_RMSSD_ms",
    "HRV_baseline_7d_ms",
    "HRV_SD_7d",
    "RHR_bpm",
    "RHR_baseline_7d_bpm",
    "Body_Battery_wake",
    "Training_Readiness",
    "deep_sleep_min",
    "skin_temp_deviation_C",
    "yesterday_RPE_1to10",
]

OPTIONAL_FIELDS = {
    "sleep_hr_last_7d": [],
    "yesterday_tier": "MODERATE",
    "yesterday_TSS": 0,
    "data_completeness_pct": 100,
}


@dataclass
class DecisionInput:
    HRV_RMSSD_ms: float
    HRV_baseline_7d_ms: float
    HRV_SD_7d: float
    RHR_bpm: float
    RHR_baseline_7d_bpm: float
    Body_Battery_wake: float
    Training_Readiness: float
    deep_sleep_min: float
    skin_temp_deviation_C: float
    yesterday_RPE_1to10: float
    sleep_hr_last_7d: list = field(default_factory=list)
    yesterday_tier: str = "MODERATE"
    yesterday_TSS: float = 0
    data_completeness_pct: float = 100


def tier_output(
    tier: str,
    duration_min: int,
    intensity_cap_pct_max_hr: int,
    zone_cap: str,
    note: str,
    triggered_rules: list,
    flags: dict,
) -> dict:
    return {
        "tier": tier,
        "duration_min": duration_min,
        "intensity_cap_pct_max_hr": intensity_cap_pct_max_hr,
        "zone_cap": zone_cap,
        "note": note,
        "triggered_rules": triggered_rules,
        "flags": flags,
    }


def compute(d: DecisionInput) -> dict:
    triggered = []
    flags = {
        "sleep_debt_override": False,
        "infection_pre_flag": False,
        "post_green_light_cap": False,
        "low_data_completeness": False,
    }

    # ---- Hard override 1: low data completeness (SOP §5.1, rule DATA_COMPLETENESS_FALLBACK) ----
    if d.data_completeness_pct < 60:
        flags["low_data_completeness"] = True
        triggered.append("DATA_COMPLETENESS_FALLBACK")
        return tier_output(
            tier="LIGHT",
            duration_min=45,
            intensity_cap_pct_max_hr=70,
            zone_cap="Z2",
            note=(
                "Insufficient baseline (data_completeness < 60%). "
                "Wear device 3 consecutive nights to rebuild HRV baseline before re-evaluating."
            ),
            triggered_rules=triggered,
            flags=flags,
        )

    # ---- Compute deltas used by multiple rules ----
    hrv_delta_sd = (d.HRV_RMSSD_ms - d.HRV_baseline_7d_ms) / d.HRV_SD_7d if d.HRV_SD_7d > 0 else 0
    rhr_delta = d.RHR_bpm - d.RHR_baseline_7d_bpm
    sleep_debt_7d = sum(max(0.0, 7.0 - h) for h in d.sleep_hr_last_7d) if d.sleep_hr_last_7d else 0.0

    # ---- Soft override 1: sleep debt (SOP §5.2, rule SLEEP_DEBT_OVERRIDE) ----
    if sleep_debt_7d >= 5.0:
        flags["sleep_debt_override"] = True
        triggered.append("SLEEP_DEBT_OVERRIDE")

    # ---- Soft override 2: infection pre-flag (SOP §7.3, rule SKIN_TEMP_ILLNESS_PRE_FLAG) ----
    infection_pre_flag = (
        d.skin_temp_deviation_C >= 0.5
        and (rhr_delta >= 3 or hrv_delta_sd <= -0.5)
    )
    if infection_pre_flag:
        flags["infection_pre_flag"] = True
        triggered.append("SKIN_TEMP_ILLNESS_PRE_FLAG")

    # ---- Soft override 3: post-green-light recovery gate (SOP §5.2) ----
    post_gl_cap = False
    if d.yesterday_tier == "GREEN_LIGHT" and d.yesterday_TSS >= 150:
        if not (
            d.HRV_RMSSD_ms >= d.HRV_baseline_7d_ms
            and d.Body_Battery_wake >= 70
            and d.yesterday_RPE_1to10 <= 7
        ):
            post_gl_cap = True
            flags["post_green_light_cap"] = True
            triggered.append("POST_GREEN_LIGHT_RECOVERY_GATE")

    # ---- Tier 1: REST (SOP §5.2, rule DAILY_INTENSITY_REST) ----
    rest_conditions = {
        "HRV<baseline-1SD": hrv_delta_sd < -1.0,
        "RHR_delta>=+5bpm": rhr_delta >= 5,
        "skin_temp_dev>=+0.6C": d.skin_temp_deviation_C >= 0.6,
        "TR<25": d.Training_Readiness < 25,
        "BB_wake<25": d.Body_Battery_wake < 25,
    }
    if any(rest_conditions.values()):
        for k, v in rest_conditions.items():
            if v:
                triggered.append(f"REST::{k}")
        return tier_output(
            tier="REST",
            duration_min=0,
            intensity_cap_pct_max_hr=0,
            zone_cap="Z0",
            note="Mandatory rest day. Optional <30 min Z1 walk for active recovery only.",
            triggered_rules=triggered,
            flags=flags,
        )

    # ---- Tier 2: LIGHT (SOP §5.2, rule DAILY_INTENSITY_LIGHT) ----
    light_conditions = {
        "HRV<baseline-0.5SD": hrv_delta_sd < -0.5,
        "TR_in_25_49": 25 <= d.Training_Readiness <= 49,
        "BB_wake_25_49": 25 <= d.Body_Battery_wake <= 49,
        "deep_sleep<45min": d.deep_sleep_min < 45,
        "RPE_yesterday>=8": d.yesterday_RPE_1to10 >= 8,
        "sleep_debt_override": flags["sleep_debt_override"],
        "infection_pre_flag": flags["infection_pre_flag"],
        "post_green_light_cap": flags["post_green_light_cap"],
    }
    if any(light_conditions.values()):
        for k, v in light_conditions.items():
            if v:
                triggered.append(f"LIGHT::{k}")
        return tier_output(
            tier="LIGHT",
            duration_min=45,
            intensity_cap_pct_max_hr=70,
            zone_cap="Z2",
            note="Aerobic base only, conversational pace. No HIIT, no threshold work.",
            triggered_rules=triggered,
            flags=flags,
        )

    # ---- Tier 4: GREEN_LIGHT (SOP §5.2, rule DAILY_INTENSITY_GREEN) ----
    # Check before MODERATE because MODERATE is the residual case.
    green_conditions = [
        ("HRV>=baseline+0.5SD", hrv_delta_sd >= 0.5),
        ("TR>=75", d.Training_Readiness >= 75),
        ("BB_wake>=75", d.Body_Battery_wake >= 75),
        ("RHR<=baseline", d.RHR_bpm <= d.RHR_baseline_7d_bpm),
        ("deep_sleep>=60min", d.deep_sleep_min >= 60),
        ("skin_temp_dev<0.3C", d.skin_temp_deviation_C < 0.3),
        ("RPE_yesterday<=6", d.yesterday_RPE_1to10 <= 6),
    ]
    if all(passed for _, passed in green_conditions):
        for k, _ in green_conditions:
            triggered.append(f"GREEN_LIGHT::{k}")
        return tier_output(
            tier="GREEN_LIGHT",
            duration_min=120,
            intensity_cap_pct_max_hr=100,
            zone_cap="Z5",
            note="HIIT / threshold / max-effort sessions authorized. Cap session TSS at 200.",
            triggered_rules=triggered,
            flags=flags,
        )

    # ---- Tier 3: MODERATE (residual) ----
    triggered.append("DAILY_INTENSITY_MODERATE::residual")
    return tier_output(
        tier="MODERATE",
        duration_min=75,
        intensity_cap_pct_max_hr=85,
        zone_cap="Z3",
        note="Tempo / threshold OK, no max-HR intervals. Z2 majority + Z3 finisher allowed.",
        triggered_rules=triggered,
        flags=flags,
    )


def load_input(args) -> DecisionInput:
    if args.input:
        with open(args.input, "r", encoding="utf-8") as f:
            raw = json.load(f)
    else:
        raw = json.load(sys.stdin)

    # Strip comment fields
    raw = {k: v for k, v in raw.items() if not k.startswith("_")}

    missing = [f for f in REQUIRED_FIELDS if f not in raw or raw[f] is None]
    if missing:
        # Fall back to LIGHT with explicit reason
        raw["data_completeness_pct"] = min(raw.get("data_completeness_pct", 100), 50)

    for k, v in OPTIONAL_FIELDS.items():
        raw.setdefault(k, v)

    # Drop fields DecisionInput doesn't know about
    allowed = set(DecisionInput.__dataclass_fields__.keys())
    raw = {k: v for k, v in raw.items() if k in allowed}

    return DecisionInput(**raw)


def main():
    p = argparse.ArgumentParser(description="Daily training-tier decision (SOP §5.2)")
    p.add_argument("--input", "-i", help="Path to morning JSON (else read stdin)")
    p.add_argument("--pretty", "-p", action="store_true", help="Pretty-print output")
    args = p.parse_args()

    d = load_input(args)
    result = compute(d)

    if args.pretty:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
