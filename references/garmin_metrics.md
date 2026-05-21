# Garmin Metric Interpretation (SOP §3)

> **How Claude uses this file:** Loaded when the user asks what a Garmin metric means, why a number matters, or how to read their HRV/RHR/Body Battery/etc. Each metric has a `is_garmin_blackbox` tag — for black-box metrics, never explain the algorithm (Garmin/Firstbeat hasn't published it); explain only the published zones and the validated cross-references.

> **Baseline windows:** HRV requires ≥21 nights to establish a personal baseline (Plews 2013). Skin temperature requires ≥3 nights. RHR uses 7d trend vs 28d baseline. Body Battery and Training Readiness are usable from the first day per Garmin docs.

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

