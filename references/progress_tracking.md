# Progress Tracking (SOP §6) — Weekly KPIs

> **How Claude uses this file:** Loaded during the Sunday weekly review (Mode 2). The eight KPIs in §6.4 are what defines "perfect execution" of the cycle. Every weekly review must report all eight with their target windows, and color-code them. If ≥2 KPIs are red, next week is automatically a deload — don't poll the user.

> **EMA constant:** Body-weight EMA uses α=0.1 per John Walker's Hacker's Diet original formula (TrendWeight standard). Do not use simple 7-day average — it's dominated by hydration noise.

---

## 第六部分:进度评估

### 6.1 体重 EMA 算法

**算法**(Walker 1991 Hacker's Diet,标准化为 α=0.1)[106]:

```
EMA_t = α × weight_t + (1 - α) × EMA_{t-1}
      = 0.1 × weight_today + 0.9 × EMA_yesterday
```

**等价 SMA 窗口**:N ≈ 2/α − 1 = **~19 天 SMA**(近似 20 天 SMA 的滞后)[106]。

**为何 α=0.1**:日常体重在 ±0.5–2 kg(0.5–2.5% BW) noise floor [108][109]。7 天 SMA 平均每点权重 1/7 ≈ 14%;α=0.1 EMA 把单日 spike 阻尼到 ~10%,而响应真趋势更快 [108]。**Trendweight.com 2008 起用此默认值**,数万用户实测 [110]。

**α 选择**[111]:

- 默认 α=0.1(20-day equivalent)
- 前 2 周(基线建立期)可用 α=0.2(9-day equivalent),敏感快速
- 慢 recomp / maintenance 阶段用 α=0.05(40-day equivalent)

### 6.2 体重 vs 体脂 vs 围度 三角验证

**三种独立信号,任何单一都不足以下结论**:

| 信号 | 工具 | 噪音底 | 频率 | 触发"真信号"阈值 |
|---|---|---|---|---|
| **体重 EMA** | 早晨空腹秤 | ±0.5–2 kg [109] | 每天 [115] | 7d EMA 变化 >0.5% BW [99] |
| **腰围** | 软尺,同一解剖位 [73] | ±0.3–0.5 cm [118] | 双周 [118] | ≥0.5–1.5 cm / 14d [73] |
| **BIA 体脂%** | Garmin Index S2 / InBody | ±3–5%(消费级 8–11%)[71][72] | 3–7 次/wk avg [117] | 2-week avg delta ≥2% BF [114] |

**经典三角组合解读**:

| 体重 | 腰围 | BIA 体脂 | 解读 |
|---|---|---|---|
| ↓ | ↓ | ↓ | **理想减脂** [69] |
| ↓ | ↓ | ↔ | 仍是减脂,BIA 噪音(信赖体重+腰围) |
| ↓ | ↔ | ↑ | **危险信号:水/糖原/LBM 在丢,脂肪没减** [113] |
| ↔ | ↓ | ↓ | **Recomp**(肌肉增长抵消脂肪流失,正信号)[112] |
| ↔ | ↔ | ↔ | 真平台(配合 14 天 EMA 平 + ≥3 客观信号)[61] |
| ↑ | ↑ | ↑ | 实际增重(审查 NEAT + 摄入) |

**Helms 2014 关键数据点**:同样总减重下,**0.7%/wk 组减脂 31%、LBM 增 2.1%;1.4%/wk 组减脂仅 21%、LBM 0%** [113]。**速率自身决定体成分结果**——这是为何 SOP 把速率作为硬约束。

### 6.3 训练表现完整性指标

**3 个独立信号必须并行追踪**:

1. **VO2max**(Garmin) [46][66]:**减脂期间应稳定或上升** [120]——卡路里限制 + 训练时绝对 VO2max 不变,相对 VO2max(/kg)因体重下降而上升 [120]。若 >1 单位下降 ≥2 周 → 警报。
2. **Aerobic decoupling (Pa:HR)**[123]:同配速心率 first-half vs second-half 漂移。**<5% = 健康有氧效率,>5% = 燃料/恢复不足** [123]。
3. **复合动作 top set × reps**(squat/bench/DL/row)[122]:相比 pre-cut baseline **下降 ≤5% = 健康;下降 >5% × 2 周 = LBM 警报;下降 >10% × 2 周 = NFOR 红线** [125][122]。

**Garmin Race Predictor** [128]:5K/10K MAPE ~5%,**作为趋势用**——一个稳定或改善的 RP 是减脂期表现完整性的强证据。

**Marco Altini 简捷规则** [60]:**"HRV 稳定 + RHR 下降 = 受控赤字";"HRV 下降 + RHR 上升 = 过度训练警报"**。

### 6.4 "完美执行减脂"的 8 个 KPI(每周看)[135]

| # | KPI | 健康区间 | 警报阈值 |
|---|---|---|---|
| 1 | 7日 EMA 周降幅 | 0.5–1.0% BW | <0.3% × 2 周 或 >1% × 1 周 [99] |
| 2 | 14 日 腰围 Δ | 0.5–1.5 cm/14d | 0 cm × 14d AND EMA 平 [73][127] |
| 3 | HRV 7d mean vs baseline | ≥ baseline − 5% [121] | < baseline − 5% × 7 days [121] |
| 4 | RHR 7d mean vs baseline | ≤ baseline + 3 bpm | > baseline + 3 bpm × 3+ days [122] |
| 5 | Deep sleep / total sleep | ≥60 min deep / ≥7h total [128] | <60 min deep × 3+ days; <7h × 5+ days [128] |
| 6 | 蛋白质达标率 | ≥90% of days hit 1.8–2.2 g/kg [129] | <80% × 1 week |
| 7 | Top-set lifts vs baseline | 在 −5% 以内 [130] | <-5% × 2 weeks [130] |
| 8 | 主观 wellness (1–5 平均) | ≥3/5 + session-RPE 在 ±1 单位 [131] | <3/5 × 7 days 或 RPE drift >1 unit |

**复合规则**:**≥2 个 KPI 同时进入警报区 × 14 天 → 重新评估赤字**(降 200 kcal 或 进入 diet break)[135]。

### 6.5 测量频率与方法

- **体重**:**每天**(Steinberg 2015 RCT 显示每日称重者 6 月多减 6.1 kg)[115]。同一时间、同一秤、起床排便后、未饮水未吃。
- **腰围**:**双周**(2 周一次;噪音底 ~0.3–0.5 cm,周周噪音多)[118]。同一解剖标志:**最低肋骨与髂前上棘连线中点**。3 次测量取均值 [73]。
- **BIA(Garmin Index S2)**:**3–7 次/wk,2-week avg 解读**(单次不可读)[117]。同时刻、同水合状态。
- **HRV**:每晚自动 ≥3 valid readings/wk(实际 7/7 自动)[10]。
- **Sleep**:每晚自动。
- **力量 top sets**:每周一次同动作记录 weight × reps × RPE。
- **VO2max**:Garmin 自动更新,每 2 周看一次趋势。
- **Race Predictor**:每月看一次趋势。

---

