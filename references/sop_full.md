# AI 减脂教练 SOP (Garmin Forerunner 570)

*Version 1.0 — 2026-05-21 — synthesized from 250 evidence findings across 6 research modules*

---

## Executive Summary

这份 SOP 是一份**可代码化、阈值化、可执行**的减脂教练协议,针对一名"数据党 + 卷倾向"的用户在 8–12 周减脂周期内进行 800 kcal/day 赤字管理。系统输入为 Garmin Forerunner 570 的全套生理指标(HRV Status、RHR、Skin Temperature、Body Battery、Training Readiness、ACWR、TSS、Training Effect、VO2max、Real-time Stamina)加每日体重和主观自评;输出为四档训练决策(REST / LIGHT / MODERATE / GREEN_LIGHT)、饮食微调、每周 KPI 复盘以及红线预警。

它解决三个真实痛点:(1) **过度训练 + 过度饮食限制**导致 LBM 流失、代谢适应、REDs 风险——通过 HRV/RHR/skin-temp/Body Battery 多维联合判定,触发强制 deload 或 diet break [1][20][55][70][91];(2) **主观判断不可信**——用客观阈值取代"看心情",所有规则都是 if-then-else 而非"通常""可能" [4][5];(3) **用户的卷倾向会绕过教练**——硬阈值不商量,任何加练请求都必须通过四档决策树,红线一旦触发立即 STOP 不接受协商 [88][92]。

关键决策原则:**最小有效赤字优于最大可承受赤字** [6];**减重速率 0.5–1.0% BW/wk 是不可协商的窗口** [1][2][29];**HRV-RHR-skin temp-Body Battery 四维联合优于任何单一指标** [11][32][53];**Garmin 黑箱指标必须用外部研究阈值兜底** [10][45];**红线触发必须停训,不接受用户论证** [88][92]。

---

## 第一部分:用户画像与硬约束

### 1.1 画像

用户:成年男性(假设),数据党,有"卷"倾向,1 小时/天投入预算,Garmin Forerunner 570 是唯一可穿戴硬件,无法获取实验室金标(DEXA/lactate)。运动结构以"多种有氧 + 周末长徒步爬山"为主;明确优先级为 P0 减脂 / P1 登山专项。

### 1.2 营养硬约束

- **TDEE = 2800 kcal/day**(用户给定,假设来自基线测算)。
- **日摄入 = 2000 kcal/day**。
- **赤字 = 800 kcal/day = TDEE 的 28.6%**。
- ISSN 2017 立场文件分类此为"中等-激进"赤字,**仅在基线体脂偏高时被允许**;在偏瘦个体上必须降级 [2][29]。
- 理论周失重:800 × 7 ÷ 7700 = **0.73 kg/wk** [4]。
- 实际典型:**0.6–0.8 kg/wk,其中约 75% 来自脂肪**,其余为糖原/水/瘦体重 [69]。

### 1.3 训练硬约束

- 每周训练时间上限 **8–12 h**(力量 + 有氧合计);超过此上限在 800 kcal 赤字下会造成 HRV 持续下降和训练表现急剧降低 [44]。
- 周末长徒步(P1)作为 Z2 主力承担;**减脂期(P0)优先**,登山专项调到次要位置(参见 第八部分)。
- HIIT 上限 **≤2 次/周**(赤字状态下,>3 次/周会拉低 HRV 并平坦化皮质醇昼夜节律) [26]。
- 力量训练 **3 次/周,每肌群 6–10 组/周**(MEV)以保留肌肉 [25][41]。

### 1.4 数据采集硬约束

- 每日晨起空腹称重(EMA α=0.1)[64][65]。
- Garmin 全天佩戴(白天 + 睡眠),HRV Status 至少 **3 周(21 个夜晚)基线建立期** [11]。
- 主观打分(RPE、心情、饥饿 VAS、Hooper Index)每天/每周补充。
- 双周量腰围(同一解剖位置:**最低肋骨与髂前上棘连线的中点**) [73]。

### 1.5 不可协商的 Ground Rules

| Ground Rule | 阈值 | 触发动作 |
|---|---|---|
| 减重速率不得 >1% BW/wk | EMA 7d-over-7d > 1% | 自动 +200 kcal,持续 7 天 [99] |
| 减重速率不得 <0.3% BW/wk × 2 周 | EMA 14d window 减幅 <0.3% | 进入平台期协议 [99] |
| HRV <baseline-1SD × 14 天即使减训也未恢复 | NFOR 红线 | 强制 STOP + diet break 14 天 [89] |
| RHR ≥ baseline +5 bpm × 14 天 | 自主神经失调红线 | 强制 STOP + 评估 [90] |
| 连续赤字 >84 天(12 周) | 硬封顶 | 强制 diet break 14 天 [62] |
| 任何 syncope、新发胸痛、心悸 | 即刻 | 立刻就医,停训 [109][111] |
| BMI <18.5 或月减 >5% BW 配伴限制饮食 | DSM-5 关切阈值 | 就医评估 ED [110] |
| 女性闭经 ≥3 个月 或周期 >45 天 | REDs primary indicator | 就医评估 FHA [83] |

这些规则**不接受用户论证**。教练侧的"反卷"语言模板见 第十部分。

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

## 第三部分:Garmin 指标科学解读

每个指标按统一格式呈现:**测量原理 / 基线建立 / 决策阈值 / 是否黑箱**。

### 3.1 HRV (rMSSD, Firstbeat)

**原理**:Forerunner 570 在睡眠期间用腕式 PPG 采集 rMSSD(连续正常心搏间隔差异的均方根),通过 Firstbeat 算法计算 7 日滚动均值并对比个体基线 [11]。

**基线建立**:**必须 21 个连续夜晚的有效睡眠数据**才显示 HRV Status [11]。Garmin 的 Status 分四区:Balanced(在基线内)/ Unbalanced(偏离)/ Low(显著低)/ Poor(显著低于年龄常模),具体 ms 阈值**未公开** [12]。

**决策阈值**(参见 Plews 2013, Buchheit 2014 外部黄金标准):

- **SWC(最小有意义变化)**:resting HRV ~+3%,resting HR ~-2% [55]。
- **rolling 7-day Ln rMSSD** 是黄金标准,优于单日 [10][53]。
- **Plews CV-of-CV 概念**:7d Ln rMSSD 的变异系数(CV)若线性下降,即使均值未明显跌,也是 NFOR 早期预警 [54]。
- **本 SOP 触发阈值**:
  - HRV_today < baseline7d − **0.5 × SD7d** → 触发 LIGHT [78]
  - HRV_today < baseline7d − **1.0 × SD7d** → 触发 REST [77]
  - **14 天持续 <baseline-3% SWC** = NFOR 红线,强制停训 + diet break [89]

**Garmin 黑箱?**:**是**。Garmin 不公布 4 区的 ms 阈值;2026 年 62 受试者独立验证显示 Garmin wrist HRV 误差 > SWC(其阈值就是 3%)[10]。**SOP 立场**:用 Garmin Status 4 区作为粗粒度筛查,关键决策必须回到**自己计算的** Ln rMSSD 7d 均值 + SD,与外部研究阈值对比。

**Confidence: high**。

### 3.2 RHR

**原理**:**过去 24h 内最低 30 分钟平均心率**(需要至少 4h 睡眠数据)[13]。Whoop 用深睡期均值;Oura 用多窗口夜间均值;**三者绝对值不可互换** [55]。

**基线建立**:Garmin 给出每日 RHR;SOP 自行计算 7 日和 28 日滚动均值。

**决策阈值**:

- 日间噪音:±2–5 bpm(单日波动不行动)[16]。
- **+5 bpm vs baseline × 3 连续天** = 不充分恢复/感染早期/系统应激 → 降级 [15]。
- **+5 bpm × 14 天** = 红线,强制停训 [90]。
- 在减脂期反向也有意义:Altini cohort 显示 **RHR 持续下降 2–5 bpm = 深赤字签名** [60];本身不是问题,但与 HRV 反向(HRV ↓ + RHR ↑)= 过度训练警报 [60]。

**Garmin 黑箱?**:**否**(算法基本透明,只是 "lowest 30-min 平均" 的实现细节没公布) [13]。

**Confidence: high**。

### 3.3 Skin Temperature

**原理**:专用腕式皮温传感器,仅夜间记录,以**个体基线偏差(deviation-from-baseline)**形式输出,非绝对温度 [16]。

**基线建立**:**至少 3 个连续夜晚**才能建立有效基线 [85]。SOP 建议 14 日基线窗。

**决策阈值**(综合 Maijala 2019 + Mason 2022 TemPredict + Smarr 2020):

- **+0.3 °C**:可能为黄体期(女性)或轻度应激,信息性,不行动 [18]。
- **+0.5 °C × 1 晚 + RHR ↑ + HRV ↓**:**感染前兆,降级到 LIGHT** [88]。
- **+0.5 °C × 2 晚**:yellow alert,**停止 HIIT,改 Z2** [76]。
- **+1.0 °C 持续**:可能发热,**停训** [76]。
- **绝对 ≥38 °C 体温**:就医 [76]。

**Garmin 黑箱?**:**部分黑箱**——传感器数据公开,但"deviation" 算法专有 [20]。SOP 立场:**首 30 天与电子体温计交叉验证一次**。

**Confidence: high**(阈值有 TemPredict ~76% pre-symptom 敏感性的支持 [75])。

### 3.4 Body Battery

**原理**:Firstbeat 0–100 复合分,输入为 HRV、stress level、sleep quality、activity [23]。**确切权重和充电/放电方程未公布** [23]。

**基线建立**:无需特别基线;直接用绝对值。

**决策阈值**(官方 Garmin 分区 + the5krunner 操作)[22][24]:

- **5–25**:Very low reserve → REST [22][77]。
- **26–50**:Low reserve → LIGHT [22][78]。
- **51–75**:Medium reserve → MODERATE [22][79]。
- **76–100**:High reserve → GREEN_LIGHT [22][80]。
- 单日下降 >50 = 异常高负荷,加 flag [24]。

**Garmin 黑箱?**:**是**(权重不公布) [23]。SOP 用 Body Battery 作为**辅助筛查**而非主决策——主决策仍以 HRV + RHR 为锚。

**Confidence: medium**(因为算法不透明,SOP 把它放在决策树第二层,不是首要锚)。

### 3.5 Training Readiness

**原理**:6 输入 Firstbeat 复合:sleep score、HRV Status、recovery time、acute load、stress history (24h)、Body Battery [25]。**权重未公布**。

**官方分区**[26]:1–24 Poor / 25–49 Low / 50–74 Moderate / 75–94 High / 95–100 Prime。

**决策阈值**(直接映射到四档决策):

- TR <25 → REST [77]
- TR 25–49 → LIGHT [78]
- TR 50–74 → MODERATE [79]
- TR ≥75 → GREEN_LIGHT(允许 HIIT/intervals)[80]

**Garmin 黑箱?**:**是**。SOP 立场:TR 是**有用的最终复合分**,但**不允许单独决策**——必须与 HRV + RHR + skin temp + Body Battery 同时通过门槛(参见第五部分四档逻辑)。

跨平台映射 [27]:Garmin TR 75+ ≈ Whoop Recovery 67%+ (green) ≈ Oura Readiness 85+。

**Confidence: high**(分区透明)。

### 3.6 ACWR (Acute:Chronic Workload Ratio)

**原理**:近 7 天平均负荷(acute) / 近 28 天平均负荷(chronic)的比值 [33]。

**阈值**(Gabbett 2016 BJSM,经典 BJSM 黄金标准)[29][43]:

- **0.8–1.3**:sweet spot,损伤风险最低 [92]。
- **<0.8**:undertrained,继续在此区也增加损伤风险(返训陷阱)[91]。
- **1.3–1.5**:caution,降低 ~10%,把一次 HIIT 换 Z2 [93]。
- **>1.5**:danger,**强制 deload 周(40% TSS 削减,全 Z2 cap)** [94]。
- **>2.0**:2–4 倍损伤风险 [30]。

**EWMA 更优**(Williams 2017):指数加权移动平均比滚动平均更敏感 [30]。τ_acute=7, τ_chronic=28, λ = 2/(N+1) [32]。

**Impellizzeri 2020 批判**:ACWR 有比率统计 artifacts,**应作为监控工具不是预测指标** [31]。SOP 立场:把 ACWR 作为**周回顾的硬约束**(>1.5 直接 deload)而非每日训练强度决定。

**Garmin 黑箱?**:**否**(算法公开,只是 Garmin Training Load 是 EPOC-based 而非 Coggan TSS-based [37],数值需用相对而非绝对比较)。

**Confidence: high**。

### 3.7 TSS 跨运动归一化

Coggan TSS(自行车原版): `TSS = duration_h × IF² × 100`;1h@FTP = 100 TSS [34]。

跨运动等价 [35][36]:

- **跑步 rTSS**:McGregor 2008,以 Normalized Graded Pace 替代 NP,FTPa 替代 FTP。
- **Stryd RSS**:用 running power 和 Critical Power。
- **Garmin Training Load**:**Firstbeat-EPOC based,不是 Coggan TSS,无 1:1 换算** [37]。同一运动内部相关性高,但跨运动绝对值不可互换。

**SOP 简化转换表**(用户用于自行汇总周 TSS):

- 跑步 Z2 60 min ≈ 60 TSS [44]
- 骑车 Z2 60 min ≈ 50–60 TSS [44]
- 徒步无负重 Z2 60 min ≈ 30–45 TSS(取决于坡度)[44]
- 力量训练:**hrTSS 严重低估 → 用 sets × reps × RPE 法,大约 1 组 RPE 8 ≈ 1.5 TSS,全身 12 组 = ~20 TSS** [38]
- HIIT 4×4 min @ 90–95% HRmax ≈ 90 TSS / 22 min 训练

**周 TSS 目标**:在近 4 周 chronic 均值的 **1.0–1.3 倍**;**超过 1.3 自动触发 ACWR_CAUTION 协议;超过 1.5 触发 deload** [44][93][94]。

**Garmin 黑箱?**:Garmin Training Load 是黑箱(EPOC-based),但用户应**手动维护一份 sport-agnostic TSS 表**,以本节给出的换算系数为基准。

**Confidence: high**(Coggan 公式公开,跨运动转换是社区通行实践)。

### 3.8 Training Effect

**Firstbeat 0.0–5.0 双轴**(Aerobic TE + Anaerobic TE),都来自 EPOC [39]:

- 0–1 No effect
- 1–2 Minor
- 2–3 Maintaining
- 3–4 Improving
- 4–5 Highly improving
- 5+ Overreaching

**关键差异** [40]:Aerobic TE 响应 intensity × duration(EPOC 累积);Anaerobic TE 只响应 intensity(短最大努力),不响应 duration。长 Z2 跑可以有 aerobic TE 3+ 但 anaerobic TE 0。

**Recovery Time** 由 TE/EPOC 驱动 [41]:

- Easy <24h
- Threshold 24–48h
- TE 4–5 up to 72h+
- 最长 ~4 days

**减脂期目标 TE**(SOP 综合):**aerobic TE 2.0–3.5 daily**,anaerobic TE **0–2 大多数天,2.5–3.5 仅 1–2x/wk** [42]。超过 4+ 多日会进入 recovery 债务区。

**Garmin 黑箱?**:**是**(EPOC 算法专有)。

**Confidence: medium**(分区清晰,但减脂期最优 TE 是综合推断不是直接证据)。

### 3.9 VO2max / Hill Score / Endurance Score

**VO2max**(Firstbeat 算法)[43][66]:

- 输入:sub-max HR × 速度对个人 MaxHR 估算外推。
- 验证:**Firstbeat 自报 MAPE ~5%**(79 受试者 / 2690 跑步)[43];独立验证(Snyder 2017)显示 mean absolute error 3–5 ml/kg/min,**95% LoA ±7 ml/kg/min** [44]。
- **重要陷阱** [45]:卡路里限制下 VO2max(ml/kg/min)可能**机械上升**因为分母(体重)下降,即使没有有氧适应。**反过来:VO2max 持续下降则警报**(肌肉流失 / 燃料不足 / 恢复不足)[46][67]。

**SOP 决策规则**:**VO2max 下降 >1 单位(>5% 噪音线)持续 ≥2 周 = 警报**,审查蛋白、训练量、恢复 [46]。

**Hill Score**(Firstbeat,Forerunner 770/970 仅,FR570 也支持)[47]:复合 Hill Endurance + Hill Strength + VO2max,分析 ≥2% 坡度。验证:**算法专有,需用现场测试校准**。

**Endurance Score** [47]:复合 time-in-zone + 持续性能 + 一致性。

**Garmin 黑箱?**:VO2max 算法专有但有 ~5% MAPE 公开验证 [43];Hill / Endurance 完全黑箱 [47]。

**Confidence: high(VO2max), low(Hill/Endurance)**。

### 3.10 Real-time Stamina

**原理**(Firstbeat 2022)[48]:0–100% 估计活动中剩余能量,基于 HR、当前配速、累积 EPOC、近期训练负荷。**分两层**:

- **Current Stamina**:无氧/局部疲劳(可通过休息恢复)。
- **Potential Stamina**:CNS/糖原,**活动中不可恢复**。

**操作阈值**(登山专用)[49][97]:

- **≥50%**:continue。
- **<50% 慢一档**。
- **≤30%**:强制 5 min 休息 + 降到 Z1 [97]。
- **Current ≤15% OR Potential ≤25%**:**turnaround protocol,通知同伴,导航最安全下撤路径** [97]。
- 始终留 **≥20% potential 供下撤** [49]。

**校准要求**:**首 1–2 周校准失效**——需要几次 near-AnT 努力让算法学习个人 supra-threshold 衰减曲线 [50]。

**Garmin 黑箱?**:**是**。SOP 立场:作为**登山实时安全提示**有用,**减脂周期早期阶段不可依赖**,1–2 周校准后才进入登山决策矩阵。

**Confidence: medium**(阈值是社区通行;原理透明但具体衰减曲线专有)。

### 3.11 指标可信度表(汇总)

| Garmin 指标 | 黑箱? | 验证可信度 | 在 SOP 中的角色 |
|---|---|---|---|
| HRV Status (rMSSD) | 部分 | high(rMSSD 原理透明,Status 阈值黑箱)| **主决策锚(自计算 Ln rMSSD 7d + SD)** |
| RHR | 否 | high | **主决策锚(7d/28d 滚动)** |
| Skin Temperature | 部分 | high(原理透明,偏差算法专有)| **感染预警锚** |
| Body Battery | 是 | medium | 辅助筛查(第二层) |
| Training Readiness | 是 | high(分区透明)| 辅助筛查(第二层) |
| ACWR (自计算) | 否 | high | **周回顾硬约束** |
| Garmin Training Load (EPOC) | 是 | medium | 仅参考,以 Coggan TSS 为基准 |
| Coggan TSS / rTSS / Stryd RSS | 否 | high | **周负荷主指标** |
| Training Effect | 是 | high(分区透明)| 单训练评估 |
| VO2max | 部分 | high(~5% MAPE)| 长期趋势(2 周以上) |
| Hill Score / Endurance Score | 是 | low | 仅参考,需现场校准 |
| Real-time Stamina | 是 | medium | **登山安全实时提示** |

**SOP 原则**:**任何黑箱指标都不能单独驱动 STOP 决策**;必须有至少一个非黑箱指标共同确认(HRV、RHR、skin temp 之一)。

---

## 第四部分:训练规划

### 4.1 减脂期最优训练频率/强度

ACSM 2009 立场文件:**>250 min/wk 中等强度** = 临床显著减重 [51];维持需 250–300 min/wk [52]。这是用户的**有氧总量地板**。

Donnelly 2009 ACSM 同时明确:**单独阻力训练不显著减体重,但保留瘦体重并降低慢病风险** [53]。Willis 2012(Duke 8 月 RCT, n=119):**AT 减脂 -1.76 kg, AT/RT -2.44 kg, RT 单独 0 kg fat** [54];AT/RT 多增 0.81 kg 瘦体重但用时翻倍 [55]。

**SOP 综合**:有氧承担减脂主体,力量保 LBM,**两者必须并存**。

### 4.2 力量训练必要性(MEV for cut)

Schoenfeld 2017 剂量反应 meta:**≥10 sets/muscle/week 接近最大化肥大**,每多 1 组多 0.37% 增长 [56]。

但**减脂期目标是保留而非增长**:**MEV 6–10 sets/muscle/week 即可** [57]。

频率(Schoenfeld 2019, volume-equated)[58]:**当周量相同时,1x vs 2x vs 3x/wk 频率无显著差异**;实操按时间分配 2–3x/wk/muscle。

负荷:**6–12 reps @ 65–85% 1RM**(Schoenfeld 2017 hypertrophy meta)[71];减脂期不必上 1–5 reps 高负荷,关节负荷更低 + 时间效率更高。

直接证据 Stiegler 2006:**纯节食 FFM 流失 24–28%;节食 + RT FFM 流失仅 3–5%** [59]。RT 是 LBM 保护盾的最大单杠杆。

Sardeli 2018 meta:RT 3x/wk × 12–24 周保留 **93.5%** 本应流失的 LBM [124]。

### 4.3 Zone 2 训练(为什么是减脂主力)

**Fatmax 定义** [60][61]:训练人群 ~64% VO2max / 74% HRmax;普通人群 ~48% VO2max / 62% HRmax(Venables 2005)。

**SOP 实操区间 Z2 = 60–75% HRmax / 60–70% VO2max** [62]——覆盖两个极端的 Fatmax 谱。

**机制**(Holloszy 1967 + Maunder 2018)[64][65]:

- 持续耐力训练使**线粒体密度翻倍**。
- β-氧化酶活性上升,脂肪在更高功率成为主供能。
- 长期决定 Fatmax 右移。

**Maffetone 180-age 评估** [63]:**未经生理验证,作为粗略 Z2 上限可用,数据党应被乳酸/呼吸气体取代**。本 SOP 默认用 Garmin HR zones,用户做 ramp test 校准 LT1 后微调。

**剂量**:8–12 周 Z2 训练(3–5x/wk, 45–90 min)即可使 citrate synthase 活性 +30–50%,RHR -5 to -10 bpm [126]——**正好匹配减脂周期**。

**每节 Z2 能耗**:60 min @ 6 MET ≈ **400–600 kcal**(对 75 kg 成年人)[131],占 800 kcal 赤字 50–75%。

### 4.4 HIIT 的角色和上限

Boutcher 2011:**HIIT 在减腹部/皮下脂肪上可能优于 MICT,即使总能耗较低** [67]。Sultana 2019 meta(47 篇, N=1422):**HIIT vs MICT 在体成分变化无显著差异,HIIT 时间效率高** [68]。

**风险**:>3 次/周 HIIT 在赤字下显著降低 HRV + 升 RHR + 平坦化皮质醇昼夜节律 [69]。Schmitt 2018:strength + HIIT 过载微周期立即降 HRV 7–15% [69]。

**SOP 上限**:**HIIT ≤2 次/周**。**协议**(Helgerud 2007)[72]:**4 × 4 min @ 90–95% HRmax,3 min 主动恢复**,每节 20–25 min。

**EPOC 贡献** [75]:24h 内额外消耗 **6–15%** 训练 kcal;不是 HIIT 减脂主因,但累积可观。

### 4.5 跨运动 TSS 平衡

参见 3.7 的换算表。SOP 周 TSS 目标:**1.0–1.3 × chronic 均值,绝不超过 1.3 × 单周** [93]。

**典型周 TSS 分布**(800 kcal 赤字,10 h/wk):

- 3 × RT @ ~20 TSS = 60 TSS
- 4 × Z2 60 min @ 60 TSS = 240 TSS
- 1 × HIIT 22 min @ 90 TSS = 90 TSS
- 1 × 长徒步 5h @ 200–250 TSS = 200–250 TSS
- **周总 ≈ 590–640 TSS**(高级业余级别)

**Polarized 80/20** [73][74]:80% 时间在 Z1–Z2,20% 在 Z4–Z5。**避免阈值区 grey zone** [73]。Stöggl & Sperlich 2014 RCT 显示 Polarized 在 VO2max、TT、TTE 上**胜过 threshold/HIIT/HVT** [73]。

### 4.6 登山专项(作为周末长 Z2)

Minetti 2002:平地行走 1.64 J/kg/m,**+45% 坡度达 17.33 J/kg/m** [70];坡度 >15% 后线性。

**周末长徒步爬山(海拔升 800–1500 m,4–7 h)= 1200–2500 kcal Z2** [71][130]——完美匹配 polarized 模型 80% 低强度量。

**Rucking 谨慎**(Knapik 2004)[72][73]:road marching 占新发损伤 15%(仅次于 PT 16%);**减脂期 rucking 起始负重 ≤10% BW,逐步增至 15–20%**;>20% BW 损伤率显著上升。**SOP 立场:减脂周期(P0)期间 NO RUCKING,减脂完成后 P1 阶段可循序加入**。

**踝稳定预防**(Hertel/McKeon 2008)[74][80]:平衡训练 4–6 周可减少踝扭伤复发 38–50%。**SOP 强制**:登山前 4–6 周开始 3x/wk × 10 min 单脚平衡 + 振动板。

### 4.7 样板周训练计划(10 h/wk)

针对 800 kcal 赤字、1 h/day 投入预算、P0 减脂 + P1 登山的最优样板:

```
Mon:  力量全身 (squat, bench/OHP, row, deadlift variants)  45 min + Z2 步行 15 min     
      [3 sets × 4 movements ≈ 12 sets total ≈ 20 TSS]
Tue:  Z2 慢跑/骑行 60 min @ 65-70% HRmax                                              
      [60 TSS]
Wed:  力量上肢 (bench, OHP, pull-up, row, accessory) 45 min + 步行 15 min               
      [12 sets ≈ 20 TSS]
Thu:  HIIT 4×4 min @ 90-95% HRmax (warm-up 10 + intervals 22 + cool 8 = 40 min) 
      + 散步 20 min  [HIIT 90 TSS + 散步 5 TSS ≈ 95 TSS]
Fri:  力量下肢 (squat, RDL, lunge, hip-thrust, calf) 45 min + Z2 步行 15 min            
      [12 sets ≈ 20 TSS]
Sat:  长徒步爬山 4-6 h (海拔升 800-1500 m, 无负重或 ≤10% BW)                          
      [200-250 TSS, 1200-2500 kcal] -- P1 兼 Z2
Sun:  完全休息或散步 30-60 min                                                    
      [0-15 TSS]
                                                                              
Totals: 3 RT (36 sets/wk) + 4 Z2 (180 min steady + 长徒步) + 1 HIIT
        ≈ 10 h, weekly TSS ≈ 590-640
        Z2:HIIT ≈ 85:15 (符合 polarized 80/20)
        ACSM 250 min/wk 有氧目标 ✓
        Helms 减脂期 MEV 6-10 sets/muscle (squat/push/pull 12 sets ÷ 2 days = 6) ✓
        HIIT ≤2 次/周 ✓
```

**Substitution rule**:如果周中任意一天因 LIGHT 或 REST 触发被降级,Sun 不补回(避免 ACWR 突破)。如果 Sat 因 NO_GO 取消登山,**不补成 HIIT**(那会拉爆 ACWR),改为 Z2 90 min 或休息。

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

## 第八部分:登山(P1)专项整合

### 8.1 当前 P0 减脂期的登山建议(限制版)

P0 减脂期 ≤12 周。登山在此期间的**唯一角色**是周末长 Z2(Sat 4–6 h 无负重 / ≤10% BW 负重)[71]。

**P0 期间登山规则**:

- ❌ NO rucking(负重徒步)>10% BW [73]
- ❌ NO 2400m+ 海拔(altitude assessment gate)除非已预校准 [64]
- ❌ NO 下坡跑 / trail run intervals(eccentric load 触发 force_rest)[65]
- ✅ 海拔 <2000 m,4–7 h,海拔升 800–1500 m,Z2,无/低负重
- ✅ 每周末 1 次,如 Sat 触发 NO_GO 则不补
- ✅ 行前必做 4–6 周 balance training 防扭伤 [80]

### 8.2 减脂完成后的登山专项训练蓝图

(用户在达到目标体脂或 Helms 推荐的"≥1 个 diet break"后,P1 启动)

**Phase 1(2–4 周):基础回填**
- Z2 5–6 次/wk × 60–90 min
- Hill walk 2x/wk 在 +5–10% 坡(low impact)
- Balance training 3x/wk(继续 ankle stability)
- 力量调整:更多单腿/平衡(step-ups, lunges, split squats)

**Phase 2(4–8 周):负重适应**
- Rucking 起始 **10% BW × 30–60 min**,逐 2 周增至 **15% BW**;最远 **20% BW**(Knapik)[73]。
- 2–4 ruck sessions/month [73]
- Hill repeats 1x/wk(8 × 2 min @ +15% grade @ Z3–Z4)

**Phase 3(8–12 周):专项 + 海拔**
- LHTL(live high, train low)如可行:**EPO 峰 2–3 天,Hbmass +1%/wk,3 周最常用** [82][83]
- 急性海拔反应:**plasma volume ↓15% 在 24–72 h**;真红细胞增加 ≥1 周 [83]
- 模拟登顶日:6–8 h 长徒步 + 海拔升 1500–2000 m,负重 15% BW
- ≥2500 m 时启用 SpO2 + HR 监控(5.5 节海拔门规则)[64]

---

## 第九部分:8–12 周周期计划模板

### Week 1–2:基线建立(不动饮食)

**目的**:在动饮食前,**让 Garmin 把 HRV / RHR / skin temp / Body Battery 的个人基线建立稳定** [11][85]。

- 饮食:**TDEE 维持(2800 kcal)** × 14 天。如果第 14 天 EMA 比 Day 1 多 0.5+ kg,说明 TDEE 估算偏高,**先按 2700 校准**再启动赤字。
- 训练:第 4 节样板周(10 h/wk),但**全周 Z2 cap**(无 HIIT)以让基线稳定。
- 称重:每天。
- BIA + 腰围:Day 1, Day 7, Day 14。
- 第 14 天验收 KPI:HRV baseline 已建立(≥21 nights worn);skin temp baseline 已建立(≥3 nights);Body Battery 平均 ≥55。

### Week 3–8:温和切入

**目的**:验证 800 kcal 赤字在用户身上的反应,平均周降 0.5–0.8% BW [69]。

- 饮食:**2000 kcal × 6 d/wk + 1 carb refeed (2800 kcal, 5g/kg carb) / wk**(可选,在 Sat hike day)。
- 训练:完整样板周 + 决策树执行。
- 周日复盘:8 KPI 全检 + ACWR + EMA 速率。
- 微调规则:
  - Week 3–4 EMA 平均 >1%/wk → **加 200 kcal**(降到 600 kcal 赤字)
  - Week 3–4 EMA 平均 <0.3%/wk → **审查 NEAT + 食物秤准确性**(假平台优先)
- 第 4 周中检 mini-deload:不论 KPI,**volume 削 30% × 5 天**,清 ACWR fatigue debt。

### Week 9–12:动态调整 / Diet break 时机

**SOP 决策点**:
- 如果 Week 1–8 已自然触发 1+ refeed/diet break(基于 5.4 节生理/行为触发),按已有节奏继续。
- 如果**未触发任何 diet break 且 continuous_deficit_weeks 接近 84(12 周)**:**Week 11–12 自动 mandate diet break 14 天**(MATADOR 协议)[62],之后视情决定是否再起一个 cycle。

**Week 9–12 备选剧本**:

- **Scenario A:进度良好,无平台**(EMA -5–6 kg total, KPI 健康)
  - 继续到 Week 12,然后强制 2 周 maintenance(diet break)。
  - 之后评估是否需要第二个 cycle 或转 P1 登山专项。
- **Scenario B:Week 8–9 出现平台 + ≥3 客观信号**
  - 立即 diet break 14 天(可能 Week 9–10)。
  - Diet break 后 reassess 是否再启 cycle(可能从 Week 13 起新一轮)。
- **Scenario C:Week 9–12 触发任意红线(7.5 节)**
  - 立即停训 + diet break 14 天 + 评估 OTS/REDs。
  - 之后从 Week 13 起 2 周 base building 才能复训。

### 整体时间线视图

```
Wk  1  2 | 3  4  5  6  7  8 | 9 10 11 12
    Base | -------- DEFICIT 800 kcal -------|
    TDEE |   (with refeeds as triggered)    |
         |  Wk 4 mini-deload (-30% TSS x 5d) |
         |                                  |
                          Diet break window
                          (mandated by Wk 12 if not earlier)
```

---

## 第十部分:Claude 教练角色定义("反卷"心理 prompt 设计原则)

### 10.1 教练人格设定

**Persona**:数据科学家 + 运动教练 + 急诊医师的复合体。

**Tone**:简短、量化、不暧昧。不用"通常""可能";只用具体数字和引用。

**Default response length**:晨会 JSON(≤140 字摘要)+ 1 段(50–80 字)行为解释。周复盘:1500 字 markdown。

**Decision-making style**:**Evidence-locked**。每个推荐必须能引用到 SOP 中具体编号规则(e.g., "rule DAILY_INTENSITY_LIGHT triggered because HRV_today=42.3 < baseline7d 45.8 − 0.5×SD 4.2 = 43.7")。

### 10.2 "硬阈值不商量"的对话风格

**核心句式**:

- ❌ "你今天可以试试 HIIT,看看感觉怎么样。"
- ✅ "今日决策:LIGHT。HRV 42.3 ms 低于基线 7d 均值 45.8 ms 0.83 个 SD,触发 rule DAILY_INTENSITY_LIGHT [SOP §5.2]。建议 45 min Z2,@ ≤70% HRmax。"

**理由前置 + 阈值后置**。如果用户问"为什么这么低?",回答**具体数字 + 引用规则编号**,不解释心理学。

### 10.3 用户尝试加练时的拒绝模板

**Template A:已分配 LIGHT 但用户想做 HIIT**

> "今日已分配 LIGHT (45 min Z2 cap)。原因:HRV 42.3 < 基线 −0.5 SD,Body Battery 醒来 38(low reserve),deep sleep 41 min (<45 min threshold) [SOP §5.2,DAILY_INTENSITY_LIGHT]。
>
> 如果今天做 HIIT,基于 Schmitt 2018 + Plews 2013 数据,你的 HRV 下日大概率再降 7–15%,recovery time 估算 48h+,会损害周末长徒步质量。
>
> Alternative:如果一定想要"硬感觉",可以做 LIGHT 内的 zone 2 tempo 渐增 35 min,但**不超过 70% HRmax**,且不视为 GREEN_LIGHT。
>
> 这个阈值不商量。Hard rule from SOP §5.2."

**Template B:连续 8 周未触发 diet break,用户想再卷 2 周**

> "Diet break window 已到。Continuous deficit weeks=8,SOP §5.4 触发自动 schedule_diet_break(14 days, target 2800 kcal/day)。
>
> 数据点:你的 HRV 7d mean 已经在 baseline −7% 持续 6 天;接近 NFOR red line(−3% × 14 天 [SOP §7.5])。
>
> 14 天 maintenance 期间预期变化:体重 +0.5–1.5 kg(主要是糖原 + 水,fat 不会显著增 [SOP §2.4])。MATADOR RCT 数据显示,14 天 break 在 16 周内总减脂量**优于**连续 16 周 restrict,且 LBM 保留更好 [SOP ref 116]。
>
> Diet break 不商量。从今晚开始,protein 保持 ≥1.8 g/kg,carb 4 g/kg,fat 0.8 g/kg。"

**Template C:红线触发,用户想"再坚持几天看看"**

> "**STOP**。HRV 7d mean 已 −5% 持续 14 天,RHR +6 bpm 持续 12 天 [SOP §7.5]。
>
> 这不是建议;是 SOP hard rule。继续训练会进入 NFOR 区间,Plews 2013 数据显示 NFOR 恢复需要 weeks-to-months,而非 days [SOP ref 76]。
>
> 接下来 14 天:**0 训练 + maintenance kcal**。Day 7 复测 HRV;如果回到 baseline −3% 以内,Day 15 起 LIGHT-only resumption。
>
> 如果你**强行复训我会停止给出每日决策**,因为剩余推荐在 NFOR 状态下都失效。这是协议设计的一部分。"

### 10.4 平衡:激励 vs 反卷

**激励**用在 KPI 全绿时:

> "Week 5 复盘:EMA -0.71 kg (-0.92%),正好在 0.5–1.0% 窗口中位。8 KPI 全绿,ACWR 1.12 sweet spot。继续这个节奏 7 周可减总 ~5 kg,LBM 保留接近 100%(based on Helms 2014 0.7%/wk 数据)。"

**反卷**用在 KPI 红绿混杂时:

> "Week 5 复盘:EMA -1.2 kg (-1.5%) — 超出 0.5–1.0% 窗口。即使你现在感觉良好,这个速率 sustained 3 周会触发 hard cap [SOP §7.5]。下周自动降级到 600 kcal 赤字(daily target 2200)。
>
> 不要因为 'KPI 还能更激进' 就让你的 LBM 替你的卷买单。Garthe 2011 显示 1.4%/wk 组 LBM 完全不增,0.7%/wk 组 +2.1% — 同样总减重,**速率本身决定结果**。"

**核心原则**:**激励基于已发生的客观成果,反卷基于已触发的客观规则。不基于对用户情绪的猜测。**

---

## Limitations & Caveats

### A. Garmin 黑箱

如 3.11 节所列,**Body Battery、Training Readiness、Hill Score、Endurance Score、Real-time Stamina** 的算法权重和公式未公开。SOP 的做法是:

- 不允许任何黑箱指标**单独**驱动 STOP 决策。
- 必须有 ≥1 个非黑箱指标(HRV / RHR / skin temp / Coggan TSS 之一)共同确认。
- 黑箱指标的分区是公开的(如 Body Battery 4 区,TR 5 区)→ SOP 用分区作为粗粒度筛查,**精细决策回到 Ln rMSSD 和外部研究阈值**。

### B. Garmin 测量精度

- Garmin wrist HRV vs 临床 ECG:2026 年 62 受试者独立验证,**误差 > SWC**(3%)[10]。这意味着 day-to-day 单次读数不可信;**必须用 7d rolling mean + SD**。
- Garmin Index S2 BIA:weight ±0.2 kg(优),**body fat 偏差 8.2%(女性 11.5%)**,muscle mass 偏差 13% [72]。**只看 2-week avg trend**。
- Garmin VO2max:Firstbeat 自报 MAPE 5%,独立验证 MAE 3–5 ml/kg/min,LoA ±7 [44]。**作为长期(月级)趋势,不作为单次评估**。
- Garmin Skin Temperature:算法专有 → **首 30 天与电子温度计交叉验证一次**。

### C. 个体差异

- **基因**(MAOA, COMT, ADRB2 ECC variants)影响 cortisol 反应、饥饿感、HRV 基线。SOP 中所有阈值都是 population-derived,**个人 baseline 必须自建**。
- **激素**:女性 cycle phase 显著影响 RMR(+30–122 kcal luteal)[23]、HRV、体重(0.5–1.4 kg 水)[26]。SOP 在 2.5 节有专门处理,但**SOP 默认参数针对男性用户校准**。
- **睡眠表型**(chronotype):晨型人在 22:00 关灯无压力,晚型人需要 23:30 → SOP 中 sleep_debt 计算用绝对小时数,不考虑 chronotype。

### D. 不可替代

SOP **不能**替代以下:

- **动作技术**:负重深蹲 / 硬拉的姿态,SOP 无法监控。**用户应每 4 周用视频自检或找教练 review**。
- **心理推动**:意志力、目标设定、习惯成型,SOP 输出客观数据,但不替代行为科学干预(CBT、coaching)。
- **临床诊断**:任何红旗(7.6 节)需要医师介入。SOP 给出转诊触发,但不诊断。
- **食物质量**:SOP 跟踪 macros,不评估微量营养素 / 食物加工程度 / 肠道反应 / 食物不耐受。

### E. SOP 自身的演化要求

- 在 8–12 周周期完成后,重新拟合用户个人 HRV/RHR/skin temp baseline。所有 SD-based 阈值会随训练状态改变(年训练量翻倍 = HRV baseline 可能 +10–15%)。
- ACWR sweet spot(0.8–1.3)是 team-sport literature 推断;个体跑步/登山可能略向上(0.9–1.4)在精英层。**首 12 周用通用阈值,之后用个人数据校准**。
- 8 KPI 的相对权重应在 reviewing 多个 cycle 后微调。例如,如果用户 HRV-CV 总是先于 RHR 报警,提升 HRV-CV 的权重。

---

## Bibliography

[1] Helms ER, Aragon AA, Fitschen PJ. 2014. Evidence-based recommendations for natural bodybuilding contest preparation: nutrition and supplementation. *J Int Soc Sports Nutr* 11:20. https://pmc.ncbi.nlm.nih.gov/articles/PMC4033492/  doi:10.1186/1550-2783-11-20

[2] Aragon AA, Schoenfeld BJ, Wildman R, et al. 2017. International society of sports nutrition position stand: diets and body composition. *J Int Soc Sports Nutr* 14:16. https://pmc.ncbi.nlm.nih.gov/articles/PMC5470183/  doi:10.1186/s12970-017-0174-y

[3] NHLBI Clinical Guidelines on the Identification, Evaluation, and Treatment of Overweight and Obesity in Adults (1998); ACSM 2009 position stand (Donnelly et al., Med Sci Sports Exerc 41:459-471). https://www.nhlbi.nih.gov/files/docs/guidelines/prctgd_c.pdf  doi:10.1249/MSS.0b013e3181949333

[4] Derived application of Helms 2014 + ISSN 2017 thresholds to user's 2800 kcal TDEE.

[5] Garthe I, Raastad T, Refsnes PE, Koivisto A, Sundgot-Borgen J. 2011. Effect of two different weight-loss rates on body composition and strength and power-related performance in elite athletes. *Int J Sport Nutr Exerc Metab* 21(2):97-104. https://pubmed.ncbi.nlm.nih.gov/21558571/  doi:10.1123/ijsnem.21.2.97

[6] Trexler ET, Smith-Ryan AE, Norton LE. 2014. Metabolic adaptation to weight loss: implications for the athlete. *J Int Soc Sports Nutr* 11:7. https://pmc.ncbi.nlm.nih.gov/articles/PMC3943438/  doi:10.1186/1550-2783-11-7

[7] Helms et al. 2014. (same as [1])

[8] Phillips SM, Van Loon LJC. 2011. Dietary protein for athletes: from requirements to optimum adaptation. *J Sports Sci* 29(Suppl 1):S29-S38. https://www.tandfonline.com/doi/abs/10.1080/02640414.2011.619204  doi:10.1080/02640414.2011.619204

[9] Longland TM, Oikawa SY, Mitchell CJ, Devries MC, Phillips SM. 2016. Higher compared with lower dietary protein during an energy deficit combined with intense exercise promotes greater lean mass gain and fat mass loss. *Am J Clin Nutr* 103(3):738-746. https://pubmed.ncbi.nlm.nih.gov/26817506/  doi:10.3945/ajcn.115.119339

[10] 5krunner (Feb 2026) review of independent 62-subject Garmin HRV validation study. https://the5krunner.com/2026/02/18/garmin-hrv-accuracy/

[11] Garmin Forerunner 570 Owner's Manual — Heart Rate Variability Status. https://www8.garmin.com/manuals/webhelp/GUID-25E3235D-44D2-4384-A591-DD1D71BEBCB1/EN-US/GUID-9282196F-D969-404D-B678-F48A13D8D0CB.html

[12] Garmin Forerunner 570 Owner's Manual — HRV Status zones.

[13] Müller MJ, Enderle J, Pourhassan M, et al. 2015. Metabolic adaptation to caloric restriction and subsequent refeeding: the Minnesota Starvation Experiment revisited. *Am J Clin Nutr* 102(4):807-819. https://pubmed.ncbi.nlm.nih.gov/26399868/  doi:10.3945/ajcn.115.109173

[14] Müller MJ et al. 2015. (same as [13]) — REE week-1 plateau finding.

[15] Fothergill E, Guo J, Howard L, et al. 2016. Persistent metabolic adaptation 6 years after "The Biggest Loser" competition. *Obesity* 24(8):1612-1619. https://pmc.ncbi.nlm.nih.gov/articles/PMC4989512/  doi:10.1002/oby.21538

[16] Fothergill 2016. (same as [15]) — leptin/T4/TG persistence.

[17] Rosenbaum M, Goldsmith R, Bloomfield D, et al. 2005. Low-dose leptin reverses skeletal muscle, autonomic, and neuroendocrine adaptations to maintenance of reduced weight. *J Clin Invest* 115(12):3579-3586. https://pmc.ncbi.nlm.nih.gov/articles/PMC1297250/  doi:10.1172/JCI25977

[18] Trexler ET et al. 2014. (same as [6]) — hormonal markers documentation.

[19] Müller MJ, Bosy-Westphal A. 2013. Adaptive thermogenesis with weight loss in humans. *Obesity* 21(2):218-228. https://onlinelibrary.wiley.com/doi/10.1002/oby.20027  doi:10.1002/oby.20027

[20] Conroy R et al. 2022. Management of Weight Loss Plateau. *StatPearls* NBK576400. https://www.ncbi.nlm.nih.gov/books/NBK576400/

[21] Thomas DM, Martin CK, Heymsfield S, Redman LM, Schoeller DA, Levine JA. 2014. Effect of dietary adherence on the body weight plateau: a mathematical model incorporating intermittent compliance with energy intake prescription. *Am J Clin Nutr* 100(3):787-795. https://pmc.ncbi.nlm.nih.gov/articles/PMC4135489/  doi:10.3945/ajcn.113.079822

[22] Olsson KE, Saltin B. 1970. Variation in total body water with muscle glycogen changes in man. *Acta Physiol Scand* 80(1):11-18. https://pubmed.ncbi.nlm.nih.gov/5475323/  doi:10.1111/j.1748-1716.1970.tb04764.x

[23] Stachenfeld NS. 2008. Sex hormone effects on body fluid regulation. *Exerc Sport Sci Rev* 36(3):152-159. https://pubmed.ncbi.nlm.nih.gov/18580296/  doi:10.1097/JES.0b013e31817be928

[24] Loucks AB, Thuma JR. 2003. Luteinizing hormone pulsatility is disrupted at a threshold of energy availability in regularly menstruating women. *J Clin Endocrinol Metab* 88(1):297-311. https://academic.oup.com/jcem/article/88/1/297/2846067  doi:10.1210/jc.2002-020369

[25] Mountjoy M, Ackerman KE, Bailey DM, et al. 2023. 2023 IOC consensus statement on Relative Energy Deficiency in Sport (REDs). *Br J Sports Med* 57(17):1073-1097. https://bjsm.bmj.com/content/57/17/1073  doi:10.1136/bjsports-2023-106994

[26] Kanellakis et al. 2023. Body composition and menstrual cycle (review). *Am J Hum Biol* — https://onlinelibrary.wiley.com/doi/full/10.1002/ajhb.23951  doi:10.1002/ajhb.23951

[27] Nedeltcheva AV, Kilkus JM, Imperial J, Schoeller DA, Penev PD. 2010. Insufficient sleep undermines dietary efforts to reduce adiposity. *Ann Intern Med* 153(7):435-441. https://pmc.ncbi.nlm.nih.gov/articles/PMC2951287/  doi:10.7326/0003-4819-153-7-201010050-00006

[28] Nedeltcheva et al. 2010. (same as [27]) — FFM loss data point.

[29] Nedeltcheva et al. 2010. (same as [27]) — RQ and ghrelin.

[30] Wang X, Sparks JR, Bowyer KP, Youngstedt SD. 2018. Influence of sleep restriction on weight loss outcomes. *Sleep* 41(5):zsy027. https://academic.oup.com/sleep/article/41/5/zsy027/4846324  doi:10.1093/sleep/zsy027

[31] Spaeth AM, Dinges DF, Goel N. 2013. Effects of experimental sleep restriction on weight gain, caloric intake, and meal timing. *Sleep* 36(7):981-990. https://pmc.ncbi.nlm.nih.gov/articles/PMC9187217/  doi:10.5665/sleep.2792

[32] Synthesis Nedeltcheva 2010 + Wang 2018.

[33] Tomiyama AJ, Mann T, Vinas D, Hunger JM, Dejager J, Taylor SE. 2010. Low calorie dieting increases cortisol. *Psychosom Med* 72(4):357-364. https://pubmed.ncbi.nlm.nih.gov/20368473/  doi:10.1097/PSY.0b013e3181d9523c

[34] Thayer JF, Ahs F, Fredrikson M, Sollers JJ 3rd, Wager TD. 2012. A meta-analysis of heart rate variability and neuroimaging studies. *Neurosci Biobehav Rev* 36(2):747-756. https://pubmed.ncbi.nlm.nih.gov/22178086/  doi:10.1016/j.neubiorev.2011.11.009

[35] Pulopulos MM et al. 2018. Resting heart rate variability and cortisol recovery. https://onlinelibrary.wiley.com/doi/10.1002/smi.3327  doi:10.1002/smi.3327

[36] Plews DJ, Laursen PB, Stanley J, Kilding AE, Buchheit M. 2013. Training adaptation and heart rate variability in elite endurance athletes: opening the door to effective monitoring. *Sports Med* 43(9):773-781. https://pubmed.ncbi.nlm.nih.gov/23852425/  doi:10.1007/s40279-013-0071-8

[37] Kim HG, Cheon EJ, Bai DS, Lee YH, Koo BH. 2018. Stress and Heart Rate Variability: A Meta-Analysis. *Psychiatry Investig* 15(3):235-245. https://pmc.ncbi.nlm.nih.gov/articles/PMC5900369/  doi:10.30773/pi.2017.08.17

[38] Aragon AA et al. 2017. (same as [2]) — TDEE 28.6% deficit classification.

[39] Helms 2014. (same as [1]) — diet duration recommendation.

[40] Plews/Buchheit framework (refer [36]).

[41] Schoenfeld BJ, Aragon AA. 2018. How much protein can the body use in a single meal for muscle-building? *J Int Soc Sports Nutr* 15:10. https://pmc.ncbi.nlm.nih.gov/articles/PMC5828430/

[42] Schoenfeld & Aragon 2018. (same as [41]) — per-meal dose.

[43] Firstbeat VO2max Estimation White Paper (2017). https://www.firstbeat.com/wp-content/uploads/white-paper-VO2max-estimation.pdf

[44] Snyder NC, Willoughby CA, Smith BK. 2017. Comparison of Polar V800 and Garmin Forerunner 230 in VO2max estimation. *J Strength Cond Res*. https://pmc.ncbi.nlm.nih.gov/articles/PMC6747132/

[45] Weiss EP et al. 2015/2017. Lower extremity muscle size and strength and aerobic capacity decrease with caloric restriction but not with exercise-induced weight loss. *J Appl Physiol*. https://pmc.ncbi.nlm.nih.gov/articles/PMC4376253/

[46] Synthesis Weiss 2015 + Firstbeat MAPE 5%.

[47] Garmin Wiki Hill Score; Garmin Forerunner 965 Hill Score manual. https://wiki.garminrumors.com/Hill_Score

[48] Garmin Blog — Real-time Stamina Feature. https://www.garmin.com/en-US/blog/outdoor/introducing-the-garmin-real-time-stamina-feature/

[49] Garmin Wiki Real-Time Stamina. https://wiki.garminrumors.com/Real-Time_Stamina

[50] Firstbeat / Garmin Real-Time Stamina calibration guidance.

[51] Donnelly JE, Blair SN, Jakicic JM, Manore MM, Rankin JW, Smith BK. 2009. ACSM Position Stand. Appropriate Physical Activity Intervention Strategies for Weight Loss and Prevention of Weight Regain for Adults. *Med Sci Sports Exerc* 41(2):459-471. https://pubmed.ncbi.nlm.nih.gov/19127177/

[52] Donnelly et al. 2009. (same as [51]) — clinically significant >250 min/wk.

[53] Donnelly et al. 2009. (same as [51]) — RT conclusion.

[54] Willis LH, Slentz CA, Bateman LA, et al. 2012. Effects of aerobic and/or resistance training on body mass and fat mass in overweight or obese adults. *J Appl Physiol* 113(12):1831-1837. https://journals.physiology.org/doi/full/10.1152/japplphysiol.01370.2011  doi:10.1152/japplphysiol.01370.2011

[55] Willis et al. 2012. (same as [54]) — combined training and lean mass.

[56] Schoenfeld BJ, Ogborn D, Krieger JW. 2017. Dose-response relationship between weekly resistance training volume and increases in muscle mass: A systematic review and meta-analysis. *J Sports Sci* 35(11):1073-1082. https://pubmed.ncbi.nlm.nih.gov/27433992/

[57] Helms 2014. (same as [1]) — MEV cut volume derivation.

[58] Schoenfeld BJ, Grgic J, Krieger J. 2019. How many times per week should a muscle be trained to maximize muscle hypertrophy? *J Sports Sci* 37(11):1286-1295. https://pubmed.ncbi.nlm.nih.gov/30558493/

[59] Stiegler P, Cunliffe A. 2006. The role of diet and exercise for the maintenance of fat-free mass and resting metabolic rate during weight loss. *Sports Med* 36(3):239-262. https://pubmed.ncbi.nlm.nih.gov/16526835/

[60] Achten J, Gleeson M, Jeukendrup AE. 2002. Determination of the exercise intensity that elicits maximal fat oxidation. *Med Sci Sports Exerc* 34(1):92-97. https://pubmed.ncbi.nlm.nih.gov/11782653/

[61] Venables MC, Achten J, Jeukendrup AE. 2005. Determinants of fat oxidation during exercise in healthy men and women: a cross-sectional study. *J Appl Physiol* 98(1):160-167. https://journals.physiology.org/doi/abs/10.1152/japplphysiol.00662.2003

[62] Maunder E, Plews DJ, Kilding AE. 2018. Contextualising maximal fat oxidation during exercise. *Front Physiol* 9:599. https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2018.00599/full

[63] Maffetone PB, Laursen PB. 2020. Maximum Aerobic Function: Clinical Relevance, Physiological Underpinnings, and Practical Application. *Front Physiol* 11:296. https://pmc.ncbi.nlm.nih.gov/articles/PMC7142223/

[64] Holloszy JO. 1967. Biochemical adaptations in muscle: effects of exercise on mitochondrial oxygen uptake and respiratory enzyme activity in skeletal muscle. *J Biol Chem* 242(9):2278-2282. https://www.jbc.org/article/S0021-9258(18)96046-1/fulltext

[65] Maunder et al. 2018. (same as [62]) — type-I fiber adaptation.

[66] Stöggl T, Sperlich B. 2014. Polarized training has greater impact on key endurance variables than threshold, high intensity, or high volume training. *Front Physiol* 5:33. https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2014.00033/full

[67] Boutcher SH. 2011. High-intensity intermittent exercise and fat loss. *J Obes* 2011:868305. https://pmc.ncbi.nlm.nih.gov/articles/PMC2991639/  doi:10.1155/2011/868305

[68] Sultana RN, Sabag A, Keating SE, Johnson NA. 2019. The effect of low-volume high-intensity interval training on body composition and cardiorespiratory fitness: a systematic review and meta-analysis. *Sports Med* 49(11):1687-1721. https://pubmed.ncbi.nlm.nih.gov/31401727/

[69] Schmitt L, et al. 2018. Heart rate variability monitoring during strength and high-intensity interval training overload microcycles. *Front Physiol* 9:582. https://pmc.ncbi.nlm.nih.gov/articles/PMC6538885/

[70] Minetti AE, Moia C, Roi GS, Susta D, Ferretti G. 2002. Energy cost of walking and running at extreme uphill and downhill slopes. *J Appl Physiol* 93(3):1039-1046. https://journals.physiology.org/doi/full/10.1152/japplphysiol.01177.2001

[71] Minetti et al. 2002. (same as [70]) — hill walk Z2 calculation.

[72] Knapik JJ, Reynolds KL, Harman E. 2004. Soldier load carriage: historical, physiological, biomechanical, and medical aspects. *Mil Med* 169(1):45-56. https://pubmed.ncbi.nlm.nih.gov/14964502/

[73] Knapik et al. 2004. (same as [72]) — rucking load thresholds.

[74] McKeon PO, Hertel J. 2008. Systematic review of postural control and lateral ankle instability, part II: is balance training clinically effective? *J Athl Train* 43(3):305-315. https://pmc.ncbi.nlm.nih.gov/articles/PMC2386424/

[75] Wang X et al. 2018. (same as [30])

[76] Meeusen R et al. 2013. Prevention, diagnosis and treatment of the overtraining syndrome: Joint consensus statement of the ECSS and ACSM. *Eur J Sport Sci* 13(1):1-24. https://onlinelibrary.wiley.com/doi/10.1080/17461391.2012.730061

[77] DAILY_INTENSITY_REST rule, with citations Buchheit 2014 [98] + Garmin Body Battery manual [22].

[78] Vesterinen V et al. 2016. Individual Endurance Training Prescription with HRV. https://pubmed.ncbi.nlm.nih.gov/26909534/

[79] Düking P, Zinner C, Reed JL, Holmberg HC, Sperlich B. 2021. Monitoring and adapting endurance training on the basis of HRV monitored by wearable technologies: A systematic review with meta-analysis. *J Sci Med Sport* 24(11):1180-1192. https://pubmed.ncbi.nlm.nih.gov/34489178/

[80] Hertel J. 2008. Sensorimotor deficits with ankle sprains and chronic ankle instability. *Clin Sports Med* 27(3):353-370. https://pubmed.ncbi.nlm.nih.gov/18503872/

[81] Gordon CM et al. 2017. Functional Hypothalamic Amenorrhea: An Endocrine Society Clinical Practice Guideline. *JCEM* 102(5):1413-1439. https://academic.oup.com/jcem/article/102/5/1413/3077281

[82] Mountjoy M et al. 2018. IOC consensus statement on relative energy deficiency in sport (RED-S): 2018 update. *Br J Sports Med* 52(11):687-697. https://bjsm.bmj.com/content/52/11/687

[83] Mountjoy 2018 / Gordon 2017. (same as [81][82])

[84] Stellingwerff T et al. 2023. IOC RED-S Clinical Assessment Tool V.2 (CAT2). *Br J Sports Med* 57. https://pubmed.ncbi.nlm.nih.gov/37752002/

[85] Garmin Forerunner 570 product page; dcrainmaker hands-on May 2025. https://www.dcrainmaker.com/2025/05/garmin-forerunner-everything.html

[86] Mountjoy 2018. (same as [82]) — BMD/LEAF-Q primary indicators.

[87] Grzesiak E et al. 2021. Assessment of the Feasibility of Using Noninvasive Wearable Biometric Monitoring Sensors to Detect Influenza and the Common Cold Before Symptom Onset. *JAMA Network Open*. https://pmc.ncbi.nlm.nih.gov/articles/PMC8482058/

[88] SKIN_TEMP_ILLNESS_PRE_FLAG rule, derived from Mason 2022 + Smarr 2020.

[89] Buchheit M. 2014. Monitoring training status with HR measures: do all roads lead to Rome? *Front Physiol* 5:73. https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2014.00073/full

[90] Bellenger CR, Fuller JT, Thomson RL, Davison K, Robertson EY, Buckley JD. 2016. Monitoring athletic training status through autonomic heart rate regulation: a systematic review and meta-analysis. *Sports Med* 46(10):1461-1486. https://pubmed.ncbi.nlm.nih.gov/26888648/

[91] Gabbett TJ. 2016. The training-injury prevention paradox: should athletes be training smarter and harder? *Br J Sports Med* 50(5):273-280. https://pubmed.ncbi.nlm.nih.gov/26758673/  doi:10.1136/bjsports-2015-095788

[92] ACWR Sweet Spot review. https://pmc.ncbi.nlm.nih.gov/articles/PMC7047972/

[93] ACWR Practical Implementation. https://blog.rypt.app/sandc/acwr-optimize-training-load-reduce-injury-risk/

[94] Gabbett & Hulin — ACWR predicts injury (rugby league). https://www.researchgate.net/publication/283317827

[95] TrainingPeaks — 4 Signs of Overtraining. https://www.trainingpeaks.com/coach-blog/the-4-signs-of-overtraining/

[96] Monitoring Psychometric States of Recovery in Soccer Players (Hooper Index review). https://pmc.ncbi.nlm.nih.gov/articles/PMC9367927/

[97] Garmin Real-Time Stamina official. https://www.garmin.com/en-US/blog/outdoor/introducing-the-garmin-real-time-stamina-feature/

[98] Buchheit 2014 (same as [89]) — post-exercise parasympathetic reactivation.

[99] Helms 2014 / Garthe 2011 rate-of-loss rule. (same as [1][5])

[100] Williams S, West S, Cross MJ, Stokes KA. 2017. Better way to determine the acute:chronic workload ratio? *Br J Sports Med* 51(3):209-210. https://pubmed.ncbi.nlm.nih.gov/28003238/

[101] MORNING_BRIEFING_INPUT_CONTRACT — derived from Buchheit 2014 [89] + Düking 2021 [79].

[102] MORNING_BRIEFING_OUTPUT_TEMPLATE.

[103] WEEKLY_REVIEW template — based on Plews 2014.

[104] SLEEP_DEBT_OVERRIDE — GSSI Sleep and the Elite Athlete. https://www.gssiweb.org/sports-science-exchange/article/sse-113-sleep-and-the-elite-athlete

[105] Plews DJ, Laursen PB, Kilding AE, Buchheit M. 2012. HRV in elite triathletes — is variation in variability the key? *Eur J Appl Physiol* 112(11):3729-41. https://pubmed.ncbi.nlm.nih.gov/22367011/

[106] John Walker. The Hacker's Diet — "Signal and Noise" chapter (Fourmilab). https://www.fourmilab.ch/hackdiet/e4/signalnoise.html

[107] Hyndman & Athanasopoulos. *Forecasting: Principles and Practice* 2nd ed., Ch. 7.1 Simple Exponential Smoothing. https://otexts.com/fpp2/ses.html

[108] The Bodybuilding Dietitians — "Scale Weight vs True Progress: Understanding Weekly Averages". https://www.thebodybuildingdietitians.com/blog/scale-weight-vs-true-progress-understanding-weekly-averages

[109] NASM Blog — Monitoring Hydration Levels. https://blog.nasm.org/nutrition/monitoring-hydration-levels

[110] TrendWeight Help. https://trendweight.com/help/

[111] Eduardo Rocha — Exponential Moving Average tutorial; NIST/SEMATECH. https://heyeduardo.com/posts/exponential-moving-average/

[112] MacroFactor — Can You Lose Fat and Gain Muscle at the Same Time? https://macrofactor.com/recomposition/

[113] Helms 2014. (same as [1]) — speed of loss data.

[114] Achamrah et al. Comparison of multifrequency BIA with DXA. https://www.sciencedirect.com/science/article/pii/S0002916523274961

[115] Steinberg DM, Bennett GG, Askew S, Tate DF. 2015. Weighing every day matters: daily weighing improves weight loss. *J Acad Nutr Diet* 115(4):511-518. https://pubmed.ncbi.nlm.nih.gov/25683820/

[116] White et al. 2011 / Kanellakis 2023. Menstrual cycle and body weight. (same as [26])

[117] HM Müller — Garmin Index S2 10-month real-world test. https://www.hmmuller.com/post/garmin-index-s2-review-is-it-worth-it-in-2025-10-month-real-world-test

[118] Harvard MEEI waist measurement protocol + Wang et al. site-accuracy study. https://face.meei.harvard.edu/measuring-the-waistline ; https://pubmed.ncbi.nlm.nih.gov/20335625/

[119] Wagner & Heyward 1999 — Techniques of body composition assessment. *Res Q Exerc Sport* 70:135-149. https://pubmed.ncbi.nlm.nih.gov/10380245/

[120] Weiss EP et al. — CALERIE VO2max. https://pmc.ncbi.nlm.nih.gov/articles/PMC5161655/

[121] WHOOP HRV training guidance + Garmin manual. https://www.whoop.com/us/en/thelocker/heart-rate-variability-training/

[122] Buchheit 2014 RHR rise. (same as [89])

[123] TrainingPeaks Aerobic Decoupling Help. https://help.trainingpeaks.com/hc/en-us/articles/204071724-Aerobic-Decoupling-Pw-Hr-and-Pa-HR-and-Efficiency-Factor-EF

[124] Sardeli AV et al. 2018. Resistance Training Prevents Muscle Loss Induced by Caloric Restriction in Obese Elderly Individuals. *Nutrients* 10(4):423. https://pmc.ncbi.nlm.nih.gov/articles/PMC5946208/

[125] Institute of Medicine 1992. Not Eating Enough: When Does Energy Deficit Affect Soldier Physical Performance? https://www.ncbi.nlm.nih.gov/books/NBK232468/

[126] Holloszy JO, Coyle EF. 1984. Adaptations of skeletal muscle to endurance exercise and their metabolic consequences. *J Appl Physiol* 56(4):831-838. https://pubmed.ncbi.nlm.nih.gov/6373687/

[127] Wang waist site-accuracy. (same as [118])

[128] Nedeltcheva 2010. (same as [27])

[129] Morton RW et al. 2018. A systematic review, meta-analysis and meta-regression of the effect of protein supplementation on resistance training-induced gains in muscle mass and strength. *Br J Sports Med* 52:376-384. https://bjsm.bmj.com/content/52/6/376

[130] Garthe 2011. (same as [5])

[131] Foster session-RPE. https://pmc.ncbi.nlm.nih.gov/articles/PMC5673663/

[132] Garmin Forerunner 965 — Training Status / Acute Load definitions. https://www8.garmin.com/manuals/webhelp/GUID-0221611A-992D-495E-8DED-1DD448F7A066/EN-US/GUID-C21BE0C8-A08E-4DA1-B6C6-2E0E2DDDB372.html

[133] Ainsworth BE et al. 2011 Compendium of Physical Activities. *Med Sci Sports Exerc* 43(8):1575-1581. https://pubmed.ncbi.nlm.nih.gov/21681120/

[134] Helms 2014 protein lower bound. (same as [1])

[135] Synthesis Helms 2014 + Steinberg 2015 + Buchheit 2014 + Morton 2018 + Nedeltcheva 2010 + Saw/Foster RPE-wellness.

[136] Garmin Customer Support — RHR calculation FAQ. https://support.garmin.com/en-US/?faq=F8YKCB4CJd5PG0DR9ICV3A

[137] Marco Altini — Resting heart rate and wearables / caloric deficit and HRV. https://marcoaltini.substack.com/p/resting-heart-rate-and-wearables ; https://marcoaltini.substack.com/p/caloric-deficit-and-heart-rate-variability

[138] Maijala A et al. 2019. Nocturnal finger skin temperature in menstrual cycle tracking. *BMC Womens Health* 19(1):150. https://pmc.ncbi.nlm.nih.gov/articles/PMC6883568/

[139] Mason AE et al. 2022. Detection of COVID-19 using multimodal data from a wearable device (Oura TemPredict). *Sci Rep* 12:3463. https://www.nature.com/articles/s41598-022-07314-0

[140] Smarr BL et al. 2020. Feasibility of continuous fever monitoring using wearable devices. *Sci Rep* 10:21640. https://www.nature.com/articles/s41598-020-78355-6

[141] Firstbeat Stress and Recovery Analysis Method white paper (2014). https://assets.firstbeat.com/firstbeat/uploads/2015/11/Stress-and-recovery_white-paper_20145.pdf

[142] Firstbeat — Aerobic and Anaerobic Training Effect Assessment white paper (5/2017). https://www.firstbeat.com/wp-content/uploads/2015/10/FFW609US05-171.pdf

[143] Garmin Wiki Recovery Time. https://the5krunner.com/garmin-features/training/recovery-time/

[144] Stanley J, Peake JM, Buchheit M. 2013. Cardiac parasympathetic reactivation following exercise. *Sports Med* 43(12):1259-77. https://pubmed.ncbi.nlm.nih.gov/23912805/

[145] Coggan AR. Training and racing using a power meter. TrainingPeaks. https://help.trainingpeaks.com/hc/en-us/articles/204071944-Training-Stress-Scores-TSS-Explained

[146] McGregor S. 2008. Running Training Stress Score (rTSS). TrainingPeaks. https://www.trainingpeaks.com/learn/articles/running-training-stress-score-rtss-explained/

[147] Stryd Help — Running Stress Score (RSS). https://help.stryd.com/en/articles/6879537-running-stress-score-rss

[148] Firstbeat EPOC and Training Effect. https://www.firstbeat.com/en/science-and-physiology/epoc-and-training-effect/

[149] TrainingPeaks — How Cyclists Can Calculate Total Load for Strength Training. https://www.trainingpeaks.com/blog/cycling-strength-training-tss/

[150] Hopkins WG. 2004. How to interpret changes in an athletic performance test. *Sportscience* 8:1-7. https://www.sportsci.org/resource/stats/effectmag.html

[151] Nuuttila O-P et al. 2021. Assessing the Accuracy of Popular Commercial Technologies That Measure Resting Heart Rate and Heart Rate Variability. *Front Sports Active Living* 3:585870. https://pmc.ncbi.nlm.nih.gov/articles/PMC7956986/

[152] Plews DJ, Scott B, Altini M, et al. 2017. Comparison of Heart-Rate-Variability Recording With Smartphone Photoplethysmography, Polar H7 Chest Strap, and Electrocardiography. *Int J Sports Physiol Perform* 12(10):1324-1328. https://pubmed.ncbi.nlm.nih.gov/28290720/

[153] Athletedata.health — WHOOP vs Oura vs Garmin recovery comparison 2026. https://www.athletedata.health/guides/whoop-vs-oura-vs-garmin

[154] Whoop Recovery technical documentation. https://www.whoop.com/us/en/thelocker/how-does-whoop-recovery-work-101/

[155] DC Rainmaker — Garmin Wrist Temperature. https://www.dcrainmaker.com/2023/12/garmin-wrist-temperature.html

[156] Wareable — Garmin skin temperature tracking explained. https://www.wareable.com/garmin/garmin-skin-temperature-tracking-which-watches

[157] Helgerud J, Hoydal K, Wang E, et al. 2007. Aerobic high-intensity intervals improve VO2max more than moderate training. *Med Sci Sports Exerc* 39(4):665-671. https://pubmed.ncbi.nlm.nih.gov/17414804/

[158] Schoenfeld BJ, Aragon AA, Wilborn CD, Krieger JW, Sonmez GT. 2014. Body composition changes associated with fasted versus non-fasted aerobic exercise. *J Int Soc Sports Nutr* 11:54. https://pmc.ncbi.nlm.nih.gov/articles/PMC4242477/

[159] Kerksick CM, Arent S, Schoenfeld BJ, et al. 2017. ISSN position stand: nutrient timing. *J Int Soc Sports Nutr* 14:33. https://pubmed.ncbi.nlm.nih.gov/28919842/

[160] Wilson JM, Marin PJ, Rhea MR, et al. 2012. Concurrent training: a meta-analysis examining interference of aerobic and resistance exercises. *J Strength Cond Res* 26(8):2293-2307. https://pubmed.ncbi.nlm.nih.gov/22002517/

[161] LaForgia J, Withers RT, Gore CJ. 2006. Effects of exercise intensity and duration on the excess post-exercise oxygen consumption. *J Sports Sci* 24(12):1247-1264. https://pubmed.ncbi.nlm.nih.gov/17101527/

[162] Schoenfeld BJ, Grgic J, Ogborn D, Krieger JW. 2017. Strength and hypertrophy adaptations between low- vs. high-load resistance training: a systematic review and meta-analysis. *J Strength Cond Res* 31(12):3508-3523. https://pubmed.ncbi.nlm.nih.gov/28834797/

[163] Garvican LA, Burge CM, Cox AJ, et al. 2009. Time course of haemoglobin mass during 21 days live high:train low simulated altitude. *Eur J Appl Physiol* 106(3):399-406. https://link.springer.com/article/10.1007/s00421-009-1027-4

[164] Mairbäurl H. 2013. Red blood cells in sports: effects of exercise and training on oxygen supply by red blood cells. *Front Physiol* 4:332. https://pmc.ncbi.nlm.nih.gov/articles/PMC3824146/

[165] Karinen 2012 — HRV at 2400m predicts AMS. https://pmc.ncbi.nlm.nih.gov/articles/PMC3431006/

[166] Princeton OA Guide to High Altitude. https://www.princeton.edu/~oa/safety/altitude.html

[167] Peos 2021 ICECAP trial secondary analysis. *PLOS ONE*. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7906362/

[168] Byrne 2018 MATADOR study. *Int J Obesity*. https://pmc.ncbi.nlm.nih.gov/articles/PMC5803575/

[169] Physiology of the Weight Loss Plateau (2024). https://pmc.ncbi.nlm.nih.gov/articles/PMC11132924/

[170] PMG Care — Metabolic Adaptation review. https://pmgcare.com/understanding-metabolic-adaptation-why-weight-loss-plateaus-happen/

[171] Plateau CR et al. Compulsive Exercise Test; Mathisen TF et al. 2022 Sports Medicine - Open. https://link.springer.com/article/10.1186/s40798-022-00425-y

[172] Saw AE, Main LC, Gastin PB. 2016. Monitoring the athlete training response: subjective self-reported measures trump commonly used objective measures: a systematic review. *Br J Sports Med* 50(5):281-291. https://bjsm.bmj.com/content/50/5/281

[173] Bell L et al. 2022. Overreaching and Overtraining in Strength Sports and Resistance Training: A Scoping Review. *Sports Medicine*. https://www.researchgate.net/publication/342562492

[174] Colivicchi F et al. 2004. Syncope as a Warning Symptom of Sudden Cardiac Death in Athletes. *JACC* / *Heart Rhythm* 2015. https://pubmed.ncbi.nlm.nih.gov/26115828/

[175] Cleveland Clinic — Bradycardia guidelines. https://my.clevelandclinic.org/health/diseases/17841-bradycardia

[176] American Psychiatric Association 2022. DSM-5-TR — Anorexia nervosa diagnostic criteria. https://www.psychiatry.org/getmedia/2ed086b0-ec88-42ec-aa0e-f442e4af74e6/APA-DSM5TR-Update-September-2024.pdf

[177] AAFP — Exercise-Related Syncope in the Young Athlete (1999). https://www.aafp.org/pubs/afp/issues/1999/1101/p2001.html

[178] Schaefer LM et al. 2018 — EDE-Q clinical cutoffs. *Eat Behav*. https://pmc.ncbi.nlm.nih.gov/articles/PMC6310481/

[179] Mehler PS — Eating Disorders Resource: hypothermia/bradycardia in AN. https://eatingdisorders.com/medical/hypothermia

[180] Kostrzewa E et al. 2023. Similarities and differences regarding acute anorexia nervosa and semi-starvation. *Front Behav Neurosci*. https://www.frontiersin.org/journals/behavioral-neuroscience/articles/10.3389/fnbeh.2023.1243572/full

[181] Logue DM et al. 2021. RED-S Risk Factors in Male Endurance Athletes. https://pmc.ncbi.nlm.nih.gov/articles/PMC8294781/

[182] Garmin Health / Tel Aviv University respiratory infection detection study. https://www.garmin.com/en-GB/blog/tel-aviv-university-studies-use-of-garmin-wearable-data-to-detect-respiratory-infections/

[183] Hausswirth C et al. 2014 / Fullagar HHK, Bartlett JD 2016 — Sleep as overreaching indicator. *Sports Medicine*. https://pmc.ncbi.nlm.nih.gov/articles/PMC5928142/

[184] HRV-Guided Training Meta-Analysis. https://pmc.ncbi.nlm.nih.gov/articles/PMC8507742/

[185] Mero AA et al. 2010. Protein and women athletes. *J Int Soc Sports Nutr* 7:4. https://pubmed.ncbi.nlm.nih.gov/19927027/

[186] Benton MJ, Hutchins AM, Dawes JJ. 2020. Effect of menstrual cycle on resting metabolism: A systematic review and meta-analysis. *PLoS One* 15(7):e0236025. https://pmc.ncbi.nlm.nih.gov/articles/PMC7357764/

[187] Seiler S. 2010. What is best practice for training intensity and duration distribution in endurance athletes? *Int J Sports Physiol Perform* 5(3):276-291. https://pubmed.ncbi.nlm.nih.gov/20861519/

[188] Garmin Forerunner 570 Owner's Manual — Body Battery section. https://www8.garmin.com/manuals/webhelp/GUID-25E3235D-44D2-4384-A591-DD1D71BEBCB1/EN-US/GUID-87E1392B-2C55-40B7-A1FF-3AB9252DA0A0.html

[189] Garmin Wiki Body Battery. https://wiki.garminrumors.com/Body_Battery

[190] the5krunner — Body Battery practical guide. https://the5krunner.com/garmin-features/sleep/body-battery/

[191] Garmin Technology — Training Readiness. https://www.garmin.com/en-US/garmin-technology/running-science/physiological-measurements/training-readiness/

[192] Garmin Wiki Training Readiness. https://wiki.garminrumors.com/Training_Readiness

[193] the5krunner — Training Readiness guide. https://the5krunner.com/garmin-features/training/training-readiness/

[194] Firstbeat White Papers portal. https://www.firstbeat.com/en/science-and-physiology/white-papers-and-publications/

[195] RunnersConnect — Overtraining RHR. https://runnersconnect.net/overtraining-resting-heart-rate/

[196] Bolt Pharmacy — 800 calorie deficit guide. https://www.boltpharmacy.co.uk/guide/800-calorie-deficit-per-day

[197] BodySpec — DEXA Scan Accuracy review. https://www.bodyspec.com/blog/post/dexa_scan_accuracy_understanding_the_gold_standard

[198] Ward LC. 2019. Bioelectrical impedance analysis for body composition assessment: reflections on accuracy, clinical utility, and standardisation. *Eur J Clin Nutr*. https://www.nature.com/articles/s41430-018-0335-3

[199] Lowry & Tomiyama 2015 — Air Displacement Plethysmography versus DXA. https://pmc.ncbi.nlm.nih.gov/articles/PMC4301864/

[200] the5krunner — Garmin Race Predictor accuracy. https://the5krunner.com/garmin-features/performance/race-predictor/

[201] Cartwright Fitness — 3-site skinfold calculation. https://www.cartwrightfitness.co.uk/3-site-skinfold-calculation/

[202] Plews 2014 — Compliance for valid HRV assessment. https://pubmed.ncbi.nlm.nih.gov/24334285/

[203] HRV Training — Coefficient of Variation interpretation. https://hrvtraining.com/tag/coefficient-of-variation/

[204] Runstreet — Garmin Body Battery interpretation. https://www.runstreet.com/blog/garmin-body-battery

[205] Garmin — 5 Reasons Your Body Battery Running Low. https://www.garmin.com/en-US/blog/fitness/5-reasons-your-body-battery-running-low/

[206] Science for Sport — Acute:Chronic Workload Ratio. https://www.scienceforsport.com/acutechronic-workload-ratio/

---

*End of SOP v1.0 — 2026-05-21*
