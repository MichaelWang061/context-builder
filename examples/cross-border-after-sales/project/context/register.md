# 未知登记簿 · 拓芙售后 AI 工单分流

> 每行一个未知。字段说明和例子见 `references/unknowns.md`。
>
> `type`:`fact` 事实 · `tacit` 隐性现状 · `tradeoff` 价值取舍 · `untested` 没发生过的 · `vague` 说不清的
>
> `route`:`lookup` 查 · `assume` 假设先行 · `ask` 问 · `probe` 试 · `defer` 放;可以连写,如 `lookup→defer`

| id | cell | type | route | depends_on | blocks | revisit |
|---|---|---|---|---|---|---|
| U-04 | `north_star.budget` | tacit | ask | U-03(已实,解锁) | 方案选型(现成改造 vs 定制) | 第 2 轮已问,等骆总回 |
| U-05 | `current_state.actual_practice` | tacit | ask | U-09(材料) | AI 可接步骤判断、U-10/U-11 细节 | 第 3 轮,工单导出到位后结合口述补全 |
| U-06 | `current_state.volume` 精确数与类型占比 | fact | ask | U-09 | 成功标准量化基线、分流比例 | 第 2 轮已要(旺季+平时两批),等导出 |
| U-07 | `current_state.fallback_on_exception` 完整兜底流程 | tacit | ask | U-05 | AI 出错兜底设计 | 第 3–4 轮,请人讲一次真实出岔子经过 |
| U-08 | `current_state.attempted` | tacit | ask | — | 避免重蹈覆辙 | 第 3 轮 |
| U-09 | `current_state.data_and_systems`(导出字段与数据样子) | fact | ask | — | U-05、U-06 的数据获取 | 第 2 轮已要,等骆总让同事导 |
| U-10 | `boundaries.in_out_of_scope`(「简单」的划分标准) | tacit | ask | U-05、U-06 | AI 接多少、验收 | 第 3 轮,工单样例到手后出提案请骆总核 |
| U-11 | `boundaries.needs_human_approval`(内部动作细分) | tradeoff | ask | U-05 | `agent_autonomy` 收口、红线清单完结 | 第 2 轮已问(Q1 圈选),等骆总回 |
| U-12 | `boundaries.agent_autonomy` | tradeoff | ask | U-11 | 方案(哪些环节 AI 自动跑) | 圈选结果回来后收口 |
| U-14 | `boundaries.human_only` | tradeoff | defer | U-05 | 方案 | 方案成形期 |
| U-15 | `current_state.why_so` | tacit | defer | U-05 | —(不卡下一步) | 若方案要动现有流程再问 |
| U-16 | `north_star.cost_of_inaction` | tacit | defer | — | 优先级论证(非阻塞) | 方案成形期 |
| U-17 | `boundaries.in_out_of_scope`(语言/站点范围:德语、日语是否先不接) | tradeoff | ask | U-05 | 方案范围 | 第 3 轮 |
| U-18 | `boundaries.needs_human_approval`(审批的操作形态:组长在哪审 AI 草稿、逐条还是批量、2 名组长怎么排班衔接) | tacit | defer | U-11、U-05 | 方案(审稿环节设计) | 方案成形期;上轮规则无实例,按触发器 3 记 |

另记(模糊区,不硬问):「简单的顶下来」的「简单」现在谁也说不清——等真实工单样例进来会自己变清楚,挂在 U-10 下。

---

## 归档

<!-- 变实了的移到这里,写一句它是怎么变实的 -->

| id | cell | 怎么变实的 |
|---|---|---|
| U-01 | `north_star.success_metric` | 骆总 2026-12-08 答了:定性标准(旺季简单单 AI 顶掉、人忙得过来),给不出数;现状锚点「旺季≈平时 2–3 倍、夜班 5 人接不住」入 L1-12。量化基线留给 U-06。 |
| U-02 | `north_star.hard_constraints` | 骆总 2026-12-08 定了两条大红线(对外发送全审、动钱不自主);细分动作的圈选转入 U-11 继续。 |
| U-03 | `north_star.final_decider` | 骆总本人确认「拍板,对,就我,公司就我说了算」,2026-12-08。第 1 轮假设变实,未推翻。 |
| U-13 | `boundaries.irreversible` | 被两条红线覆盖:对外发送与动钱属不可逆动作,一律人审(骆总 2026-12-08 定)。 |
