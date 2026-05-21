# Red Lines & Risk Signals (SOP §7) — "Anti-overreach" Enforcement

> **How Claude uses this file:** Loaded whenever the user shows signs of overreach, asks "should I push through this", or whenever the daily/weekly data hits one of the §7.5 hard-STOP conditions. **§7.5 and §7.6 are non-negotiable** — when triggered, the response is STOP, not "let's see how you feel". Use the verbatim refusal templates in `coach_persona.md` §10.3 Template C.

> **Trust hierarchy when a black-box metric flags:** Validated signals (HRV trend + RHR trend + skin temp) > subjective POMS / Hooper > Garmin Body Battery / Training Readiness scoring. If only black-box flags fire, downgrade tier but do not invoke red lines.

---

## 第七部分:风险预警与红线 ★用于"反卷"★

### 7.1 过度训练综合征(OTS)早期信号

**ECSS/ACSM 2013 三级分类**[76]:

- **FOR(功能性 overreaching)**:数天到数周表现下降 → 恢复后超量补偿。
- **NFOR(非功能性)**:数周到数月,可完全恢复但**无超量补偿**。
- **OTS**:>2 个月,严重身心症状,恢复需数月。

**Plews/Buchheit signature** [77]:**HRV 持续低于基线 + RHR 升高 + 主观活力下降**。

NFOR 的"variation in variability"特征 [54][79]:**HRV 均值下降 + CV 下降**(自主神经失去日间响应性)= NFOR/OTS suspected。

**POMS iceberg inversion** [78]:vigor ↓ 同时 fatigue/depression/anger/confusion ↑(p<0.0001 for predicting OTS)。比表现下降和医学异常更早 [78]。

### 7.2 RED-S / 能量缺乏严重风险

**LEA primary indicator(IOC 2023 + Endocrine Society 2017)** [70][80]:

- **EA < 30 kcal/kg FFM/day** = LEA cutoff,5 天即破坏 LH 脉冲和 T3 [24][80]。
- **闭经 ≥3 个月 / 周期 >45 天** = REDs primary indicator → 立即就医 [83]。
- **男性低 testosterone + 低 libido + 低 RMR + 恢复差** [82]。
- **CAT2 红区**:no/restricted sport participation [84]。
- **BMD z-score < −1.0** = primary [86]。
- **LEAF-Q ≥8**(female)= primary [86]。

### 7.3 感染前兆识别(2–3 天提前)

**TemPredict / Oura 2022** [75]:

- Oura 在 **症状前 2.75 天**检测到生理变化,76% 命中率 [75]。
- 个性化温度偏差**优于** 38°C 绝对截断 [76]。

**多模态早期预警**(Grzesiak 2021)[87]:任意 2+ 同时变化 = 高敏感:
- skin temp ↑
- HRV ↓
- RHR ↑
- respiratory rate ↑

验证集:H1N1 92% accuracy,rhinovirus 88% [87]。

**SOP 行动**[88]:

- skin_temp +0.5°C × 1 晚 + (RHR ↑3 或 HRV ↓0.5SD) → **infection_risk flag = true,强制 LIGHT**,提示用户观察。
- skin_temp ≥+1.0°C 持续 → **强制 STOP** [76]。
- 绝对 ≥38°C → 就医 [76]。

### 7.4 肌肉流失信号

**力量表现下降阶梯** [122][125]:

- 同 RPE 下复合动作下降 **>5%** = LBM 流失可能,降级 [122]。
- **>10% × 2 周** = NFOR/OTS 级别表现下降 [125]。

**蛋白质不足** [134]:**<2.3 g/kg LBM × 800 kcal 赤字 = 加速 LBM 流失**;立即升级到 SOP 推荐 [134]。

**RT 仍流失 LBM** [124]:meta 显示 RT 3x/wk 保留 93.5% 本应流失的 LBM;若仍掉,**赤字过深**(可能 >25% below maintenance)→ 降级赤字 [124]。

### 7.5 强制 STOP 红线(硬阈值,不商量)

**任一为真 → 立即停训 + 评估**:

| 红线 | 阈值 | 来源 |
|---|---|---|
| **HRV** | 7d mean < baseline × (1 − 3% SWC) × **14 连续天**,即使减训也未恢复 | [89] |
| **RHR** | 7d mean > baseline + 5 bpm × **14 连续天** | [90] |
| **减重** | EMA 周降 >1.5% × **3 连续周** | [91] |
| **睡眠** | 睡眠效率降 ≥10% 或深睡降 ≥30% × **1 周** | [92] |
| **力量** | 关键复合动作同 RPE 下降 >10% × **2 周** | [125] |
| **POMS** | Depression-Dejection ↑ / Vigor ↓ × **2 周** + 主观情绪崩盘 | [93] |
| **强迫性运动** | CET-A 子量表升高(刚性日程 / 用运动调情绪 / 不练就内疚)| [94] |

**红线触发动作**:停训 ≥7 天 + diet break 14 天 + 触发 第七节 7.7 反卷流程。

### 7.6 立即就医红旗

**任一为真 → 立即就医,不接受推迟**:

| 红旗 | 行动 | 来源 |
|---|---|---|
| 运动中/后晕厥(syncope) | ECG + 心脏 workup 后才能复训 | [109] |
| RHR <40 bpm + 症状(晕、累、近晕)| 心内科评估病理性 bradycardia | [110] |
| RHR >90 bpm 持续无诱因 | tachycardia 或 OTS/RED-S 厌食警示 | [110] |
| 闭经 ≥3 月 OR 周期 >45 天 | FHA workup(Endocrine Society)| [83] |
| 新发胸痛、心悸、心律失常 | 即时 ECG + troponin if acute | [111] |
| BMI <17 OR 1 月减 >5% BW + 限制饮食 | DSM-5 anorexia 评估 | [110] |
| EDE-Q ≥2.8(female 2.7 / male 1.68)| ED 专科 | [82][112] |
| 持续立位低血压 / 近晕 + 限制饮食 | 电解质 + 自主神经评估 | [113] |

### 7.7 反卷机制(HRV-guided + 强制 deload)

**核心矛盾**:用户卷,会绕过教练。**机制**:

1. **HRV-guided 训练替代自选**(Düking 2021 meta 证明 medium effect 降低损伤和过训风险 + 减少 non-responder)[114]。每日决策必须经过 5.2 节四档决策树,**不允许用户跳过**。
2. **强制 deload 周每 4–8 周一次**(Bell 2022 scoping)[115]。volume 削减 40–50% × 1 周。即使 KPI 全绿,也按周期强制执行。
3. **强制 diet break 12 周硬封顶**(Helms 2014 + MATADOR)[62][116]。不接受用户论证"我还想再卷 2 周"。
4. **强制休息日是规则而非自选**(Compulsive Exercise literature)[117]:高 CET 用户**不会自选休息**;coach-imposed 优于 self-selected。SOP 中 Sun = 默认 REST,周中如果触发 REST 不能"补到周末"。
5. **主观自评作为 HRV 互补**(Saw 2016)[118]:Hooper Index ≥20 × 3 天 → 强制 deload,即使 HRV/RHR 正常。
6. **加练请求的硬拒绝模板**(参见 第十部分)。

---

