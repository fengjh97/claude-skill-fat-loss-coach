# Nutrition Science (SOP §2)

> **How Claude uses this file:** Loaded when the user asks about calorie deficit safety, protein targets, metabolic adaptation, plateau definition, refeed/diet-break mechanics, or the science behind the 800 kcal hard floor. The bodyweight×deficit safety table (§2.1) is the single most-used decision input: when the user's EMA crosses 75 kg, the daily target auto-adjusts to 2200 kcal (-600 kcal deficit).

> **Hard constraint:** The user's daily intake floor is 2000 kcal. Do NOT recommend going below it under any circumstance. If a deficit downgrade is needed (bodyweight crosses threshold), raise intake to 2200 kcal — don't cut further.

---

## 第二部分:减脂科学底层

### 2.1 800 kcal 赤字的安全性边界

NHLBI/ACSM 临床指南规定 **500–1000 kcal/day 赤字 → 0.5–1 kg/week 减重** 是安全窗口的下限到中位 [3]。用户的 800 kcal 落在中位,但是否安全取决于**当前体重**:

| 当前体重 | 800 kcal 等价 %BW/wk | 是否在 0.5–1%/wk 窗口内 | 决策 |
|---|---|---|---|
| ≥100 kg | ~0.7% | 是 | 全速执行 |
| 80–100 kg | 0.7–0.9% | 是 | 全速执行 |
| **75–80 kg** | **~1.0–1.1%** | **边界** | 监控 EMA,如 >1% 立即降级到 600 kcal 赤字 |
| 70–75 kg | 1.1–1.2% | **超** | 降级到 600 kcal 赤字 [4] |
| <70 kg | >1.2% | **超** | 降级到 500 kcal 赤字 [1] |

**降级触发的标准操作**:当用户体重穿越 75 kg 阈值时(EMA 跨过 75.0),自动把 daily target 从 2000 kcal 上调到 2200 kcal(等价 600 kcal 赤字),保护 LBM。Helms 2014 的核心数据点:Garthe 2011 RCT 显示 0.7%/wk 减重组瘦体重**增加** 2.1%,而 1.4%/wk 组瘦体重不变 [5]。证明在训练人群里,**较慢的减重速率不仅更安全,而且体成分结果更好** [5]。

Trexler 2014 明确建议:**采用最小可产生可见减重的赤字** [6]。也就是说,如果用户 EMA 显示 0.5%/wk 减重已经达成,**不需要把赤字推到 1%/wk 极限**。

### 2.2 蛋白质摄入量精确目标

两个学派:Phillips & Van Loon 用 g/kg 总体重作单位 [8];Helms/ISSN 用 g/kg 瘦体重 (LBM) [7][12]。两者在最佳实践上汇聚:**1.8–2.4 g/kg 总体重 / 2.3–3.1 g/kg LBM**,按体重档计算如下表(假设 LBM 占体重 80%):

| 体重 (kg) | LBM 估算 (kg) | Phillips-Van Loon: 1.8–2.0 g/kg BW | Helms/ISSN: 2.3–3.1 g/kg LBM | **SOP 推荐 (g/day)** |
|---|---|---|---|---|
| 70 | 56 | 126–140 | 129–174 | **140–160** |
| 80 | 64 | 144–160 | 147–198 | **160–180** |
| 90 | 72 | 162–180 | 166–223 | **180–200** |
| 100 | 80 | 180–200 | 184–248 | **200–220** |

直接证据 Longland 2016 RCT:同样 40% 赤字下,**2.4 g/kg/day 组多增 1.2 kg 瘦体重 + 多减 1.2 kg 脂肪**,相比 1.2 g/kg/day 组 [9][41]。这是迄今为止减脂期高蛋白的最强单点证据。

**分配规则**:每餐 **0.4 g/kg/餐 × ≥4 餐** [42],减脂期上限 0.55 g/kg/餐;一天总计达到上表的目标。睡前 0.4 g/kg 酪蛋白可以稍微优化夜间合成代谢(可选)。

### 2.3 代谢适应识别(具体阈值)

代谢适应(adaptive thermogenesis, AT)的核心数据:

- Müller 2015 重测明尼苏达饥饿研究:50% 赤字 3 周后,排除 FFM 和 FM 变化的 **AT = 108 kcal/day = 整个 REE 下降的 48%** [13]。
- Müller 2015 同时证明:**REE 下降在第 1 周完成,第 2–3 周不再加深** [14]。这意味着 refeed/diet break 针对的是急性而非渐进机制——这是后续决策树的科学基础。
- Fothergill 2016 "Biggest Loser" 6 年追踪:RMR 仍 **比基线低 704 kcal/day**;AT 在第 6 年甚至**从 -275 kcal/d 加深到 -499 kcal/d** [15]。Leptin 在 6 年后仍降 32.7% [16]。
- Rosenbaum 2005:低剂量 leptin 替代**恢复 80–100% 的 REE 减损** [17],机制上证明 leptin 是代谢钳的信号枢纽。

**操作阈值**:RMR 实测下降 **>10% 超出 FFM/FM 预测** = "临床显著 AT" [19]。但用户没有金属 hood 实测 RMR,所以本 SOP 用**间接代理**:HRV 持续下行 + RHR 上行 + Body Battery <40 + Training Readiness <50 持续 7+ 天 = AT 信号触发 diet break 协议 [61][62]。

### 2.4 平台期 vs 假平台

**真平台 (Conroy 2022)**:体重变化 <0.5% / 月 持续 ≥3 个月,且依从性已确认 [20]。

**假平台**(更常见):

- 短停滞 2–4 周大多是**水/糖原噪音** [20]。每克糖原绑 ~3 g 水,一次 500 g 高碳水 refeed 可在 24–48h 内推秤 1–2 kg 上行而**零脂肪增加** [22]。
- Hall 2014 数学模型证明:多数早平台其实是**间歇性饮食不依从** [21]。
- 女性黄体期水潴留 **0.5–1.4 kg(典型),up to 2.3 kg** [23][116],可遮蔽 1 kg 真实脂肪流失 7–14 天。

**SOP 判定逻辑(EMA-based)**:用 7d EMA(α=0.1) 平滑,要求 **14 天 EMA 跌幅 <0.5% BW** **且** ≥3 个客观信号(HRV<baseline-0.5SD, RHR>baseline+3, skin temp>baseline+0.3°C, Body Battery 7d 均值 <45)同时存在,才判定为"真平台"并启动 14 天 diet break [60][61]。否则视为假平台,行动 = 审查摄入/NEAT [61]。

### 2.5 性别特异性(女性 LEA 风险)

虽然画像默认为男性,SOP 仍记录女性专属阈值以备扩展:

- **LEA 阈值:EA = (摄入 kcal − 运动 kcal) / FFM 〈 30 kcal/kg FFM/day** [24][70]。Loucks 2003 直接证明:5 天 EA <30 即可破坏 LH 脉冲并降低 T3 [24]。
- 2023 IOC REDs 共识:**漏经 ≥3 个月 或周期 >45 天 = REDs primary indicator,必须立即降低赤字并就医** [25][83]。
- 女性月经周期对体重的混淆:黄体期 RMR 高 30–122 kcal/day [23],水潴留 0.5–1.4 kg 可全完遮蔽 1 kg 真实脂肪流失 7–14 天 [26][116]。**SOP 操作:女性体重对比按周期内同相位(follicular-vs-follicular)而非周对比** [26]。
- LEAF-Q 评分 ≥8 = LEA primary indicator,需就医 [81]。

用户当前画像男性可跳过这一节的执行,但 SOP 框架本身保留女性专属阈值。

### 2.6 睡眠 / 皮质醇 / HRV 的相互作用

睡眠是减脂期最大的杠杆之一,但**几乎没有用户主动调**:

- Nedeltcheva 2010 RCT:同样减重总量下,5.5h 睡眠组**脂肪流失仅 0.6 kg vs 8.5h 组的 1.4 kg(减 55%);瘦体重流失反向多 60%** [27][28][45]。
- 短睡眠组呼吸商从 0.80 → 0.83,**脂肪氧化被抑制** [29]。
- Wang 2018:8 周减脂期,每周仅有 5 晚减睡 ~1h 已显著降低脂肪流失占比 [30]。
- Spaeth 2013:4h 睡眠 vs 10h 自发摄入多 308 kcal/day [31],生理饥饿驱动饮食偏移。
- **SOP 操作阈值**:慢性睡眠 <6 h/night = 严重损害减脂结果;≥7 h 恢复正常底物分配 [32]。

皮质醇/HRV 联动:

- Tomiyama 2010:**1200 kcal/day 赤字 3 周即升高昼夜皮质醇** [33]。
- Kim 2018 meta:慢性压力降低 HF/total HRV,效应量 d=0.3–0.5 [37]。
- Pulopulos 2018:高 HRV 个体压力后 20 min 内皮质醇恢复基线,低 HRV 个体需 >60 min [35]。
- **SOP 阈值**:7-day 滚动 RMSSD 比 30-day 基线下降 **≥7–10% = 谨慎信号;≥15–20% = 强烈压力旗** [36][102]。

互动后果:**deficit + 睡眠不足 + 高皮质醇 = LBM 加速流失 + 减脂卡壳**。SOP 通过强制 LIGHT 档(见 第五部分)在睡眠债 ≥5h 时自动降级 [104],绕过用户"想加练"的倾向。

---

