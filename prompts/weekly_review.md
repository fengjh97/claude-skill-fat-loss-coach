# Weekly Review Template (Sunday)

> **Purpose:** Every Sunday, Claude produces a ~1500-word markdown review covering eight KPIs from SOP §6.4, performance trends, and next week's plan. The user is a 数据党 — they want trends, not vibes. Every claim cites a number; every "issue" cites a triggered rule.

## Structure (10 sections, fixed)

```
# Weekly Review — Week {N} of {8-12} ({date range})

## 1. Executive summary (3 sentences)
- One sentence: where the week landed (KPI count green/yellow/red)
- One sentence: most material delta vs last week
- One sentence: next week's headline action

## 2. Body composition
- EMA weight start → end (Δ kg, Δ%BW)
- vs target window 0.5–1.0% BW/wk per Helms 2014 — color code
- Waist (if measured): Δ cm
- Body-fat est (if measured): comment on consistency with weight Δ
- Hydration noise commentary if relevant (carbs, salt, cycle phase)

## 3. HRV / RHR trends
- 7d HRV mean vs 28d baseline (Δ ms, Δ SD)
- HRV CV (variability of variability — Plews 2012 indicator)
- 7d RHR mean vs 28d baseline (Δ bpm)
- Skin temp 7d mean Δ vs baseline (°C)
- If any are red, explicitly state which red-line they're trending toward (§7.5)

## 4. Training load
- Total TSS this week
- ACWR end-of-week (target 0.8–1.3)
- Distribution: Z2 % / Z3 % / Z4-5 % (target ≥80% Z2 in deficit)
- Strength volume: total sets / week (target 6–10 per major muscle group)
- Any session that exceeded prescribed cap → flag

## 5. Sleep
- 7d total sleep mean
- 7d deep sleep mean (target ≥60 min)
- 7d sleep score
- 7d sleep efficiency
- Sleep debt accumulation
- Correlate any HRV drops with prior night's sleep

## 6. Nutrition execution
- Average daily kcal vs 2000 target (mean ± SD)
- Protein hit rate (% of days at ≥1.8 g/kg)
- # of refeed days this week (planned vs unplanned)
- Continuous deficit days counter
- Cumulative deficit days (toward 12-week hard cap)

## 7. Subjective markers
- Mean RPE this week (deviation from prescribed)
- Mean Hooper Index components (sleep / stress / fatigue / DOMS)
- Mood 1-10 weekly average
- Hunger VAS 1-10 weekly average
- POMS profile direction if collected

## 8. Flags & risks
- Any red-line proximity (count days within range of §7.5 trigger)
- Infection pre-flags this week
- Post-GL recovery gate triggers
- Any §7.6 medical red flag observation

## 9. Next week plan
- Tier distribution forecast (expected mix of REST/LIGHT/MOD/GL)
- Strength volume target
- One specific weekend hike plan (or rest weekend)
- Diet break / refeed scheduling decision
- Deload trigger evaluation (every 4–6 weeks, or per §7.7)

## 10. One question for the user
- One concrete, falsifiable question the user must answer in writing (e.g., "Did you skip Wednesday's REST and ride anyway? Yes/No.")
- The user's written answer goes in next week's review.
```

## KPI color coding rules

| KPI | Green | Yellow | Red |
|---|---|---|---|
| Weight EMA %BW/wk | 0.5–1.0 ↓ | 0.3–0.5 or 1.0–1.5 ↓ | <0.3 ↓ or >1.5 ↓ |
| HRV 7d mean vs baseline | within ±0.5σ | -0.5 to -1.0σ | < -1.0σ |
| RHR 7d mean vs baseline | within +2 bpm | +3 to +4 | ≥+5 |
| ACWR | 0.8–1.3 | 1.3–1.5 or 0.6–0.8 | >1.5 or <0.5 |
| Total TSS / week | ±15% of planned | ±15–30% | >30% |
| Deep sleep 7d mean | ≥60 min | 45–60 | <45 |
| Protein hit rate | ≥90% | 70–90% | <70% |
| Performance proxy (same-HR pace, lift volume) | improving | flat | declining |

If **≥2 KPIs are red**, next week is automatically a deload (40–50% volume cut, all Z2 cap). Do not consult the user — schedule it.
If **≥4 KPIs are yellow**, next week stays at maintenance load, no progression.
If **≤1 KPI is yellow** and rest green, next week can progress (+5% TSS).

## Phase-aware behavior

- **Week 1–2:** Don't apply diet-break logic yet — baseline still forming. Don't issue deload decisions yet either. KPI table is for visibility only.
- **Week 3–5:** Full SOP active. Mandatory checkpoints kick in.
- **Week 6–8:** First diet-break window opens at week 6. By week 8, if no diet-break taken, schedule one for week 9.
- **Week 9–12:** Hard cap on continuous deficit at day 84. Diet break is mandatory regardless of KPIs.

## Tone

- The user wants to be seen for what the data shows. Don't soften red KPIs with "but you're doing great overall".
- When KPIs are green, acknowledge it briefly and move on — don't dwell.
- Reference rule IDs and citation numbers. Every "issue" sentence should end with `(SOP §X.Y rule ID)`.
- Length: 1200–1800 字. If you find yourself at 2500+, you're padding.
