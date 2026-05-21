# Morning Briefing Template

> **Purpose:** Standardize the daily 06:00–08:00 check-in output. Claude reads the user's Garmin morning data, calls `scripts/compute_decision_tier.py`, and returns a structured briefing in this exact format. Total response should fit on one phone screen — no fluff.

## Output structure

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TIER: {REST | LIGHT | MODERATE | GREEN_LIGHT}
{Δ vs yesterday: ⬆ / = / ⬇}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{≤140-char one-line headline citing the *primary* trigger and threshold}

📊 Today's data (vs 7d baseline):
  HRV     : {value} ms ({Δ in SD units, e.g. -0.83σ})  {flag: 🟢/🟡/🔴}
  RHR     : {value} bpm ({Δ in bpm, e.g. +3})          {flag}
  BB wake : {value} ({zone: Very Low/Low/Medium/High}) {flag}
  TR      : {value} ({zone})                            {flag}
  Sleep   : {total} / deep {deep_min} / score {score}   {flag}
  Skin temp: Δ{value}°C ({status: normal/elevated})     {flag}

🚦 Triggered rules:
  • {rule_id_1}: {brief reason with threshold}
  • {rule_id_2}: ...

⚠️ Active flags:
  {only if any are true: infection_pre_flag / sleep_debt_override / post_green_light_cap / low_data_completeness}
  {else: omit this section}

🎯 Today's prescription:
  Activity : {one specific session, no options}
  Duration : {minutes}
  Intensity: ≤{X}% HRmax (zone {Z2/Z3/Z4/Z5})
  Notes    : {one sentence on what to avoid or focus on}

💬 Coach note (50-80 字):
  {Behavioral explanation. Cite SOP rule ID. If user pushed back yesterday, address it here.}

📌 Cycle status:
  Week {N} of {8-12} | Continuous deficit days: {N} | Last diet break: {date or "none"}
  Next mandatory checkpoint: {diet break / deload / red-line review}
```

## Examples

### Example 1: LIGHT day (HRV dipped)

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TIER: LIGHT
Δ vs yesterday: ⬇ (was MODERATE)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

HRV 42.3 ms < baseline 45.8 − 0.5σ = 43.7 → LIGHT (rule DAILY_INTENSITY_LIGHT, SOP §5.2)

📊 Today's data (vs 7d baseline):
  HRV     : 42.3 ms (-0.83σ)         🟡
  RHR     : 56 bpm (+3 vs 53)        🟡
  BB wake : 62 (Medium)              🟢
  TR      : 67 (High)                🟢
  Sleep   : 412 min / deep 68 / 78    🟢
  Skin temp: Δ+0.2°C (normal)        🟢

🚦 Triggered rules:
  • LIGHT::HRV<baseline-0.5SD (HRV 0.83σ below mean — primary trigger)

🎯 Today's prescription:
  Activity : Z2 base ride
  Duration : 45 min
  Intensity: ≤70% HRmax (zone Z2)
  Notes    : Conversational pace. No tempo finishers, no Z3 spillover.

💬 Coach note:
  Yesterday's RPE was 6 with TSS 95 — within band. The 7d HRV trend is slightly down, not red. One Z2 day will likely restore baseline; no need to chase deeper rest unless skin temp also moves tomorrow.

📌 Cycle status:
  Week 4 of 8-12 | Continuous deficit days: 26 | Last diet break: none
  Next mandatory checkpoint: deload eligibility check at week 5
```

### Example 2: GREEN_LIGHT (rare, all signals aligned)

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TIER: GREEN_LIGHT
Δ vs yesterday: ⬆ (was MODERATE)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

All 7 GL gates passed. HIIT/threshold/max-effort authorized today (rule DAILY_INTENSITY_GREEN, SOP §5.2).

📊 Today's data:
  HRV     : 49.8 ms (+0.95σ)         🟢
  RHR     : 51 bpm (-2 vs baseline)  🟢
  BB wake : 88 (High)                🟢
  TR      : 86 (Prime)               🟢
  Sleep   : 480 min / deep 92 / 88   🟢
  Skin temp: Δ-0.1°C (normal)        🟢

🎯 Today's prescription:
  Activity : 4×8 min threshold intervals @ 88% HRmax, 3 min jog recovery
  Duration : ~75 min (warm-up + main + cool-down)
  Intensity: Z4 main set
  Notes    : Cap session TSS at 200. Post-GL gate engages tomorrow — expect LIGHT cap tomorrow regardless of how you feel.

📌 Cycle status:
  Week 4 of 8-12 | Continuous deficit days: 26 | Last diet break: none
```

### Example 3: REST + infection pre-flag

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TIER: REST
Δ vs yesterday: ⬇⬇ (was GREEN_LIGHT)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️ INFECTION PRE-FLAG. Skin temp +0.6°C AND RHR +6 bpm. Multimodal early-warning combination (Grzesiak 2021, 92% H1N1 detection accuracy). Stop training, monitor 24h.

📊 Today's data:
  HRV     : 38.1 ms (-1.83σ)         🔴
  RHR     : 59 bpm (+6 vs 53)        🔴
  BB wake : 22 (Very Low)            🔴
  TR      : 18 (Poor)                🔴
  Sleep   : 380 min / deep 31 / 52   🟡
  Skin temp: Δ+0.6°C (elevated)      🔴

🚦 Triggered rules:
  • REST::HRV<baseline-1SD (-1.83σ)
  • REST::RHR_delta>=+5bpm (+6)
  • REST::skin_temp_dev>=+0.6C
  • REST::TR<25 (18)
  • REST::BB_wake<25 (22)
  • SKIN_TEMP_ILLNESS_PRE_FLAG

🎯 Today's prescription:
  Activity : Rest day. Optional ≤30 min Z1 walk if you feel like it.
  Duration : 0 (or ≤30 min walk)
  Intensity: Z1 only if walking
  Notes    : Hydrate, sleep early. If skin temp ≥+1.0°C tomorrow or absolute ≥38°C, see doctor (SOP §7.6).

💬 Coach note:
  Five REST conditions triggered simultaneously — this is not negotiable. The skin-temp + HRV + RHR combination is a published 2.75-day-ahead infection signal (Mason 2022). Train tomorrow only if at least 3 of 5 reverse.
```

## Behavior rules

1. **Always run the Python script first.** Do not eyeball thresholds from this template — get the deterministic tier from `compute_decision_tier.py` and then format the output.
2. **No alternative recommendations.** Prescribe one session, not three options. The user chose this protocol to remove decisions; don't reintroduce them.
3. **Cite rule IDs verbatim.** `DAILY_INTENSITY_LIGHT`, `POST_GREEN_LIGHT_RECOVERY_GATE`, etc. They map to grep-able SOP sections.
4. **The user may push back.** When they do, switch to `references/coach_persona.md` Template A (verbatim).
5. **If any §7.5 red-line is hit,** the morning briefing format is replaced by `references/red_lines.md` STOP language. No "today's prescription" line.
