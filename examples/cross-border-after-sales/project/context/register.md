# 未知登记簿 · 拓芙售后 AI 工单分流

> 每行一个未知。字段说明和例子见 `references/unknowns.md`。
>
> `type`:`fact` 事实 · `tacit` 隐性现状 · `tradeoff` 价值取舍 · `untested` 没发生过的 · `vague` 说不清的
>
> `route`:`lookup` 查 · `assume` 假设先行 · `ask` 问 · `probe` 试 · `defer` 放;可以连写,如 `lookup→defer`

| id | cell | type | route | depends_on | blocks | revisit |
|---|---|---|---|---|---|---|
| U-04 | `north_star.budget`(具体数) | tacit | ask(流程反转:我方先出比价单,骆总审) | 比价单(我方出) | 方案选型收窄 | 比价单交骆总后 |
| U-05 | `current_state.actual_practice`(完整流转图) | tacit | ask | U-06(平时批次+全月) | 「简单/复杂」划分提案的最终版 | 平时批次到手后,结合口述补全 |
| U-06 | `current_state.volume`(全月量+平时批次+11 月是否全月) | fact | ask | —(李岚在办) | 成功标准量化基线、分流比例、「2–3 倍」核实 | 李岚给平时批次时(骆总说约等两天,约 2026-12-10) |
| U-07 | `current_state.fallback_on_exception`(完整兜底经过) | tacit | ask | U-05 | AI 出错兜底设计 | 方案成形期,请李岚或组长讲一次真实经过 |
| U-17 | `boundaries.in_out_of_scope`(语言/站点范围;新增:速卖通等简介未列平台是否在列) | tradeoff | ask | U-05 | 方案范围 | 划分提案时一并请骆总定 |
| U-19 | `current_state.actual_practice`(退款额度分级的具体数字与规则) | tacit | ask | —(问李岚/组长即可,不必劳骆总) | 动钱红线落地设计、方案 | 方案成形期 |
| U-18 | `boundaries.needs_human_approval`(审批的操作形态:组长在哪审 AI 草稿、逐条还是批量、2 名组长怎么排班衔接) | tacit | defer | U-05 | 方案(审稿环节设计) | 方案成形期 |
| U-14 | `boundaries.human_only`(收口) | tradeoff | defer | U-05 | 方案 | 完整流转图后 |
| U-15 | `current_state.why_so` | tacit | defer | U-05 | —(不卡下一步) | 若方案要动现有流程再问 |
| U-16 | `north_star.cost_of_inaction` | tacit | defer | — | 优先级论证(非阻塞) | 方案成形期 |

另记(模糊区,不硬问):11 月导出是否全月(挂在 U-06);「简单」边界随全月数据自明(挂在划分提案)。

---

## 归档

<!-- 变实了的移到这里,写一句它是怎么变实的 -->

| id | cell | 怎么变实的 |
|---|---|---|
| U-01 | `north_star.success_metric` | 骆总 2026-12-08 答了:定性标准(旺季简单单 AI 顶掉、人忙得过来),给不出数;现状锚点入 L1-12。量化基线留给 U-06。 |
| U-02 | `north_star.hard_constraints` | 骆总 2026-12-08 定了两条大红线;细分动作经第 2 轮圈选收口(红线二加严为「连建议都不给」),转 L3。 |
| U-03 | `north_star.final_decider` | 骆总本人确认「拍板,对,就我,公司就我说了算」,2026-12-08。 |
| U-13 | `boundaries.irreversible` | 被两条红线覆盖;申诉类经圈选加码——连起草都先人工(骆总 2026-12-08)。 |
| U-08 | `current_state.attempted` | 骆总 2026-12-08 答:2021 年花约 4.8 万上一套系统,一线用不来,半年退掉,此后没再弄(入 L1-22)。 |
| U-09 | `current_state.data_and_systems`(导出能力与字段) | 导出可行、12 列字段已见(李岚导出的 11 月样例,自查 2026-12-08);旧数据难导属事实,归入 U-06 依赖与 L1-20。 |
| U-10 | `boundaries.in_out_of_scope`(「简单」的划分标准) | 方向已定(照流程能回,不定死);样例画像已出(🟡 13 条);最终版等全月数据+平时批次,并入 U-05/U-06 的划分提案,不再单列。 |
| U-11 | `boundaries.needs_human_approval`(内部动作细分) | 骆总 2026-12-08 圈选:①④可自主(①带死规矩),②③不圈并加码(入 L1-18、L3)。 |
| U-12 | `boundaries.agent_autonomy` | 随圈选收口:仅自动关单(死规矩)+台账更新两项自主,其余一律人(骆总 2026-12-08)。 |
