# Decision Tree — Daily Training Tier (SOP §5)

> **How Claude uses this file:** Loaded when the user asks for today's training decision, or pushes back on a tier already issued. Treat this as the canonical source for the 4-tier logic. The Python implementation in `../scripts/compute_decision_tier.py` matches this file rule-for-rule; **prefer running the script over reasoning through the rules by hand** — it's faster and impossible to drift on. Cite rule IDs (e.g., `DAILY_INTENSITY_LIGHT`, `POST_GREEN_LIGHT_RECOVERY_GATE`) when explaining decisions to the user.

> **Black-box guard:** No single Garmin proprietary metric (Body Battery / Training Readiness / Hill Score) may push the tier to REST alone — at least one validated metric (HRV / RHR / skin temp / Coggan TSS) must corroborate. See `sop_full.md` Limitations §A.

---

## 第五部分:每日执行决策树 ★最重要的章节★

### 5.1 输入数据契约(JSON Schema)

每日晨起 (06:00–08:00 local) 必须提供以下 19 字段 [101]:

```json
{
  "date": "2026-05-21",
  "body_weight_kg": 78.4,
  "body_weight_EMA_7d_kg": 79.1,
  "HRV_RMSSD_ms": 42.3,
  "HRV_baseline_7d_ms": 45.8,
  "HRV_SD_7d": 4.2,
  "RHR_bpm": 56,
  "RHR_baseline_7d_bpm": 53,
  "Body_Battery_wake": 62,
  "sleep_total_min": 412,
  "deep_sleep_min": 68,
  "REM_sleep_min": 78,
  "sleep_score": 78,
  "skin_temp_deviation_C": 0.2,
  "Training_Readiness": 67,
  "ACWR": 1.15,
  "yesterday_TSS": 95,
  "yesterday_RPE_1to10": 6,
  "subjective_hunger_VAS_1to10": 5,
  "subjective_mood_1to10": 7,
  "planned_activity_today": "Z2_60min"
}
```

**完整性约束**:HRV baseline 必须基于 ≥21 个连续夜晚 [11];skin temp baseline 必须基于 ≥3 个连续夜晚 [85]。若 `data_completeness_pct < 60` → **强制 LIGHT 档,提示用户连续佩戴 3 晚以重建基线** [103]。

### 5.2 4 档决策树

#### Tier 1: REST(强制休息)

**触发条件(任一为真)** [77]:

```
HRV_today < HRV_baseline_7d - 1.0 * HRV_SD_7d
OR
RHR_7d_trend >= +5 bpm vs 28d_baseline
OR
skin_temp_dev >= +0.6 C vs 14d_baseline
OR
Training_Readiness < 25
OR
Body_Battery_wake < 25
```

**输出**:`{tier: "REST", duration_min: 0, intensity_cap: "Z0", notes: "可选 active recovery <30 min @ Z1 散步"}`。

**科学基础**:RHR >+5 bpm × 3+ 天是经典 functional-overreaching/illness 标志(Dressendorfer 1985,Buchheit 2014 重引)[15][77]。HRV 跌 >1 SD = 副交感撤回 [55]。Skin temp +0.6 °C = 前症状感染高敏感性 [76]。Garmin Body Battery <25 = "Very Low",官方建议休息 [22]。

#### Tier 2: LIGHT(轻量训练)

**触发条件(NOT REST 且任一为真)** [78]:

```
HRV_today < HRV_baseline_7d - 0.5 * HRV_SD_7d
OR Training_Readiness in [25, 49]
OR Body_Battery_wake in [25, 49]
OR deep_sleep_min < 45
OR RPE_yesterday >= 8
OR sleep_debt_7d >= 5 hours        # rule SLEEP_DEBT_OVERRIDE [104]
OR (skin_temp_dev >= +0.5 C × 1 night AND (RHR > baseline+3 OR HRV < baseline-0.5SD))   # SKIP_TEMP_ILLNESS_PRE_FLAG [88]
```

**输出**:`{tier: "LIGHT", duration_min: 45, intensity_cap_pctMaxHR: 70, zone_cap: "Z2", notes: "Aerobic base only, conversational pace"}`。

**科学基础**:Vesterinen 2016 用 LnRMSSD7d 外于 mean ± 0.5SD 来 downgrade 训练强度 [78];Garmin TR 25–49 = "Low" 建议 easy/Z2 [26];Deep sleep <45 min 低于 7–9h 正常下限 [27];RPE ≥8 yesterday 预测下日 HRV 下降。

#### Tier 3: MODERATE(中等训练)

**触发条件(NOT REST or LIGHT 且全部为真)** [79]:

```
HRV_today within ±0.5 * SD of baseline_7d
AND Training_Readiness in [50, 74]
AND Body_Battery_wake in [50, 74]
AND RPE_yesterday < 8
```

**输出**:`{tier: "MODERATE", duration_min: 75, intensity_cap_pctMaxHR: 85, zone_cap: "Z3", notes: "Tempo/threshold OK, no max-HR intervals"}`。

**科学基础**:HRV 在 SWC band 内 = 自主神经已适应,Düking 2021 meta 显示在此区分配中等课节带来等效或更优适应,non-responder 更少 [79]。

#### Tier 4: GREEN_LIGHT(全开训练)

**触发条件(全部为真)** [80]:

```
HRV_today >= HRV_baseline_7d + 0.5 * HRV_SD_7d
AND Training_Readiness >= 75
AND Body_Battery_wake >= 75
AND RHR_today <= RHR_baseline_7d
AND deep_sleep_min >= 60
AND skin_temp_dev < +0.3 C
AND RPE_yesterday <= 6
```

**输出**:`{tier: "GREEN_LIGHT", duration_min: 120, intensity_cap_pctMaxHR: 100, zone_cap: "Z5", notes: "HIIT / threshold / max-effort sessions authorized"}`。

**科学基础**:Vesterinen 2016 + Plews/Laursen 仅在 LnRMSSD 在或高于 SWC band 时分配 high-intensity [78][80];Garmin TR ≥75 = "High",官方触发硬训练 [26][80]。RHR 不高于基线 + skin temp 正常 + deep sleep ≥60 = 无感染/睡眠债污染。

#### Cross-tier override: POST_GREEN_LIGHT_RECOVERY_GATE [98]

```
if yesterday_tier == "GREEN_LIGHT" AND yesterday_TSS >= 150:
    today_tier_max_allowed = "LIGHT"
    UNLESS (HRV_today >= HRV_baseline_7d AND Body_Battery_wake >= 70 AND RPE_yesterday <= 7)
```

**目的**:防止 2 天叠加 HIIT 导致 ACWR spike + NFOR。

#### Complete decision pseudocode

```python
def daily_decision_tier(d):
    # Hard override #1: low data completeness
    if d.HRV_baseline_7d_ms is None or d.data_completeness_pct < 60:
        return tier_output("LIGHT", duration_min=45, intensity_cap=70, zone="Z2",
                           note="Insufficient baseline. Wear device 3 consecutive nights.")
    
    # Hard override #2: sleep debt
    sleep_debt_7d = sum(max(0, 7.0 - h) for h in d.sleep_hr_last_7d)
    if sleep_debt_7d >= 5.0:
        forced_min_tier = "LIGHT"  # capture but proceed
    else:
        forced_min_tier = None
    
    # Hard override #3: infection pre-flag
    infection_pre_flag = (d.skin_temp_dev >= 0.5 and 
                          (d.RHR > d.RHR_baseline_7d + 3 or 
                           d.HRV < d.HRV_baseline_7d - 0.5 * d.HRV_SD_7d))
    
    # Hard override #4: post-green-light
    post_gl_cap = False
    if d.yesterday_tier == "GREEN_LIGHT" and d.yesterday_TSS >= 150:
        if not (d.HRV >= d.HRV_baseline_7d 
                and d.Body_Battery_wake >= 70 
                and d.RPE_yesterday <= 7):
            post_gl_cap = True  # cap at LIGHT
    
    # Tier 1: REST
    if (d.HRV < d.HRV_baseline_7d - 1.0 * d.HRV_SD_7d
            or (d.RHR_7d_mean - d.RHR_28d_baseline) >= 5
            or d.skin_temp_dev >= 0.6
            or d.Training_Readiness < 25
            or d.Body_Battery_wake < 25):
        return tier_output("REST", duration_min=0, intensity_cap=0, zone="Z0",
                           note="Active recovery walk <30 min @ Z1 optional")
    
    # Tier 2: LIGHT
    if (d.HRV < d.HRV_baseline_7d - 0.5 * d.HRV_SD_7d
            or 25 <= d.Training_Readiness <= 49
            or 25 <= d.Body_Battery_wake <= 49
            or d.deep_sleep_min < 45
            or d.RPE_yesterday >= 8
            or forced_min_tier == "LIGHT"
            or infection_pre_flag
            or post_gl_cap):
        return tier_output("LIGHT", duration_min=45, intensity_cap=70, zone="Z2",
                           note="Aerobic base only")
    
    # Tier 4: GREEN_LIGHT (checked before Tier 3 because Tier 3 is the residual)
    if (d.HRV >= d.HRV_baseline_7d + 0.5 * d.HRV_SD_7d
            and d.Training_Readiness >= 75
            and d.Body_Battery_wake >= 75
            and d.RHR <= d.RHR_baseline_7d
            and d.deep_sleep_min >= 60
            and d.skin_temp_dev < 0.3
            and d.RPE_yesterday <= 6):
        return tier_output("GREEN_LIGHT", duration_min=120, intensity_cap=100,
                           zone="Z5", note="HIIT/threshold/max-effort OK")
    
    # Tier 3: MODERATE (residual)
    return tier_output("MODERATE", duration_min=75, intensity_cap=85, zone="Z3",
                       note="Tempo/threshold OK, no max-HR intervals")
```

### 5.3 ACWR 周负荷调整规则

每周日复盘时计算 ACWR(EWMA 推荐,τ_acute=7, τ_chronic=28)[32]:

```python
def weekly_load_adjustment(acwr, current_week_TSS):
    if acwr < 0.5:
        return current_week_TSS * 1.15, "ramp up (severe detrain)"   # [91]
    if acwr < 0.8:
        return current_week_TSS * 1.10, "ramp up cautiously"        # [91]
    if 0.8 <= acwr <= 1.3:
        return current_week_TSS * 1.05, "safe progressive overload"  # [92]
    if 1.3 < acwr <= 1.5:
        return current_week_TSS * 0.90, "caution: -10%, swap 1 HIIT→Z2"  # [93]
    if acwr > 1.5:
        return current_week_TSS * 0.60, "MANDATE DELOAD, all Z2 cap"     # [94]
```

**Additional guard:WEEKLY_TSS_DELTA_SPIKE_GUARD** [95]:即使 ACWR 还在区间内,若 `(this_week_TSS - last_week_TSS) / last_week_TSS > 0.20`,则 cap this week at last_week × 1.20。

**Hooper Index override** [96]:每天主观打 4 项(sleep quality, stress, fatigue, DOMS,各 1–7),求和。**Hooper ≥20 持续 3 天 = 强制 deload 周 + 全周 Z2 cap**,无论 ACWR 多少 [96]。

### 5.4 饮食微调规则:refeed / diet break 触发条件

#### Refeed(1 天,生理触发)[57]:

```
if (HRV < baseline_7d - 1.0*SD for >=3 of last 5 days)
   OR (RHR_7d > RHR_28d_baseline + 4 bpm)
   OR (Body_Battery_wake_7d_mean < 35):
    schedule_refeed_today(
        target_kcal = TDEE_maintenance (2800),
        carb_g = 5 g/kg_bodyweight,
        fat_g = 0.6 g/kg,
        protein_g = 2.0 g/kg,
        duration_days = 1
    )
```

#### Refeed(1 天,行为触发)[58]:

```
if (subjective_hunger_VAS >= 8/10 for >=4 of last 7 days)
   OR (session_RPE > expected_RPE + 2 for >=3 sessions in 7 days):
    schedule_refeed_today(target_kcal=TDEE_maint, carb_g=5/kg, duration_days=1)
```

#### Diet break(14 天,Helms/MATADOR 协议)[59]:

```
if continuous_deficit_weeks >= 8:
    if (weight_EMA_7d unchanged for >=14 days
        AND >=3 of [HRV<baseline, RHR>baseline, skin_temp>baseline, BB<40] true):
        schedule_diet_break(target_kcal=2800, duration_days=14)
```

#### Hard cap: MAX_CONSECUTIVE_DEFICIT_DAYS [62]:

```
if consecutive_deficit_days >= 84 (12 weeks) AND no diet break in window:
    mandate_diet_break(duration_days=14)   # 不接受用户论证
```

#### Diet break length selector [60]:

```
def diet_break_length():
    if continuous_deficit_weeks in [4,6] and signals_mild():
        return 5
    elif continuous_deficit_weeks in [6,10] and signals_moderate():
        return 7
    elif continuous_deficit_weeks >= 10 or signals_severe():
        return 14
    else:
        return 0

# signals_severe definition: any 2 of:
#   HRV_7d_mean < baseline - 1SD
#   RHR_7d > baseline + 5 bpm
#   BB_wake_7d_mean < 30
#   weight_EMA flat >= 21d
```

#### Carb-only vs full refeed [61]:

```
if duration_days == 1:
    CARB_REFEED(carb = 5 g/kg, fat = baseline, protein = 2.0 g/kg)
elif duration_days >= 5:
    FULL_REFEED(all macros to maintenance,
                carb >= 4 g/kg, fat >= 0.8 g/kg, protein = 2.0 g/kg)
```

### 5.5 登山 GO / NO-GO 决策

#### Trail/hill GO/NO-GO [63]:

```
def hike_decision(d):
    checks = [
        d.HRV >= d.HRV_baseline_7d - 0.5 * d.HRV_SD_7d,
        d.Body_Battery_wake >= 60,
        d.Training_Readiness >= 50,
        d.skin_temp_dev < 0.5,
        d.RHR <= d.RHR_baseline_7d + 3,
        d.deep_sleep_min_last_night >= 60
    ]
    n_passed = sum(checks)
    if n_passed == 6:
        return "GO"  # full plan
    if (6 - n_passed) >= 2:
        return "NO_GO"
    return "CONDITIONAL_GO"  # Z2 cap, duration_cap_hr = 4
```

#### 海拔门(>2500 m)[64]:

```
if planned_max_altitude_m >= 2500:
    require pre_hike_SpO2 >= 95% at sea_level
    require first_hour_HR_at_altitude < 0.75 * MaxHR
    if at_altitude_SpO2_during_exercise <= 91%
       OR (HR_rest_at_altitude >= HR_rest_sealevel + 20):
        enforce_descent_500m AND rest_24h
    acclimatization: 1-3 days per 1000m above 2500m
```

#### Real-time stamina trigger [49][66]:

```
during_hike:
    if current_stamina_pct <= 30:
        mandate_rest_5min AND drop_intensity_to_Z1
    if current_stamina_pct <= 15 OR potential_stamina_pct <= 25:
        trigger_turnaround_protocol(notify_partner=True,
                                    navigate_to_safest_descent)
```

#### Post-hike force rest [65]:

```
if yesterday_hike_TSS >= 250
   OR yesterday_hike_duration_hr >= 6
   OR yesterday_hike_elevation_gain_m >= 1500:
    force_today_REST
    force_tomorrow_LIGHT
    require_HRV_recovery_to_baseline before next GREEN_LIGHT
```

### 5.6 每日"晨会"输出 JSON 模板 [102]

```json
{
  "date": "2026-05-21",
  "decision_tier": "MODERATE",
  "duration_cap_min": 75,
  "intensity_cap_zone": "Z3",
  "intensity_cap_pctMaxHR": 85,
  "fueling": {
    "kcal_target": 2000,
    "carb_g": 200,
    "protein_g": 170,
    "fat_g": 67,
    "refeed_flag": false,
    "diet_break_flag": false
  },
  "flags": {
    "plateau": false,
    "infection_risk": false,
    "overreaching": false,
    "hunger_drift": false
  },
  "reasoning": [
    "DAILY_INTENSITY_MODERATE: HRV within ±0.5 SD, TR=67, BB=62, RPE_yesterday=6",
    "POST_GREEN_LIGHT_RECOVERY_GATE: not triggered (yesterday was Z2 MODERATE)"
  ],
  "alerts": [],
  "one_line_summary": "MODERATE. 75 min Z2-Z3 OK. Hit protein 170g. EMA -0.6 kg this week, on target."
}
```

**Summary 字符数硬上限 140**(适合推送通知)。

### 5.7 每周"复盘"Markdown 模板 [103]

每周日 20:00 local 推送。10 节固定结构,目标字数 ~1500:

```markdown
# Weekly Review — Week N of 12 (2026-05-15 to 2026-05-21)

## 1. Executive Summary
- 3-5 bullets: 本周 KPI vs 计划

## 2. Body Composition
- EMA change (kg, %): -0.62 kg / -0.78% (target 0.5-1.0%) — ON TARGET
- Compliance score: 87%
- Plateau flag: NO

## 3. HRV / RHR Trend
- Weekly mean Ln rMSSD: 3.74 (baseline 3.78)
- Ln rMSSD CV: 6.2% (last week 5.8%) — STABLE
- RHR 7d mean: 54.2 (28d baseline 53.5) — STABLE
- Interpretation: STABLE [or IMPROVING / DEGRADING]

## 4. Training Load
- Weekly TSS: 614 (last week 588)
- ACWR: 1.14 (sweet spot 0.8-1.3) — SAFE
- Sessions by tier: REST=1, LIGHT=1, MOD=4, GL=1
- Time Z1-Z2 vs Z3-Z5: 84% / 16% (target 80/20)

## 5. Sleep
- Avg total: 7h 12m
- Avg deep: 68 min (target ≥60)
- Avg REM: 84 min
- Consistency: 78%

## 6. Nutrition
- Avg daily kcal: 2018 (target 2000)
- Deficit kcal: 782 (target 800)
- Protein g/kg mean: 2.1 (target 1.8-2.4)
- Refeed count: 1
- Diet break active: NO

## 7. Subjective
- Hooper Index weekly avg: 14.5 (alert ≥20)
- Hunger VAS avg: 5.2
- Mood avg: 7.1
- Energy avg: 6.8

## 8. Flags & Risks
- Infection risk days: 0
- Overreaching days: 0
- Plateau days: 0

## 9. Next Week Plan
- Tier distribution target: 1 REST + 1 LIGHT + 4 MOD + 1 GL
- Planned TSS: 614 × 1.05 = ~645
- ACWR target: 1.10-1.20
- Refeed plan: 1 carb refeed Sat post-hike
- Diet break plan: NO (continuous deficit weeks=4)
- Key workouts: Tue Z2 75min; Thu HIIT 4×4; Sat hike

## 10. One Question for User
- "周中你的 deep sleep 在 65-72 min 比较稳;周末降到 50 min,可能是周六 hike 后晚睡。下周尝试 hike 当晚 22:30 关灯试试?"
```

#### HRV CV interpretation rule [105]:

```
if (mean rising) AND (CV falling): "POSITIVE_ADAPTATION"
elif (mean falling) AND (CV rising): "MALADAPTATION_RISK"
elif (mean falling) AND (CV falling): "NON_FUNCTIONAL_OVERREACHING_SUSPECTED"
                                       (escalate to deload)
```

---

