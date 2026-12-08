# 未知登记簿 · 波哥工作室 · AI 帮出短视频选题

> 每行一个未知。字段说明和例子见 `references/unknowns.md`。
>
> `type`:`fact` 事实 · `tacit` 隐性现状 · `tradeoff` 价值取舍 · `untested` 没发生过的 · `vague` 说不清的
>
> `route`:`lookup` 查 · `assume` 假设先行 · `ask` 问 · `probe` 试 · `defer` 放;可以连写,如 `lookup→defer`

> 状态:客户已于 2026-12-08 叫停,暂不发问。下面各项按「何时重看」复工,不催。

| id | cell | type | route | depends_on | blocks | revisit |
|---|---|---|---|---|---|---|
| U-05 | `north_star.why_now` | tacit | ask | — | 紧迫度、优先级论证 | 复工后 |
| U-08 | `current_state.attempted`(选题上试过啥办法,含试没试过 AI 工具) | tacit | ask | — | 选型避坑 | 复工后 |
| U-13 | `north_star.cost_of_inaction`(🟡 推断待核) | tacit | defer | — | 优先级论证 | 方案成形期 |
| U-16 | `current_state.fallback_on_exception`(选题会想不出来怎么兜;临时插单怎么排) | tacit | defer | — | 兜底设计 | 复工后 |
| U-17 | `boundaries.agent_autonomy`(AI 自主分级完整清单) | tradeoff | defer | U-12(已实) | 方案成形 | 方案成形期 |
| U-18 | `boundaries.irreversible`(不可逆清单完整化) | tacit | defer | — | 红线清单完整化 | 方案成形期 |
| U-19 | `north_star.hard_constraints`(数据去向说明,支撑红线③:商家资料喂给 AI 会到哪、谁看得见;呈现要求按 L1-28,不许拿「技术」糊弄) | fact | lookup | — | 方案清单、红线③兑现 | 摆方案价目清单前必须查清 |
| U-22 | `current_state.data_and_systems`(强记往期视频链接,小何打包) | fact | ask | — | 强记试点物料完整 | 材料到了即入账 |
| U-23 | `current_state.how_business_runs`(周产量口径:口述 30 条/周 vs 播放表 13 周 13 行,见表只记部分还是口径不同) | fact | ask | — | AI 每周出点子量级、半小时目标的实感 | 复工后首问 |
| U-24 | `current_state.glossary`(选题「类型」统一类目,现 12 种叫法并存) | tradeoff | ask | — | 点子单的类目设计、判「新」的准确性 | 方案清单呈现时给波哥定 |
| U-25 | `current_state.key_roles`(阿杰/婷婷/小蔡/小何 与岗位的对应) | fact | ask | — | 谁用 AI、数据归置交谁 | 复工后 |
| U-26 | `current_state.data_and_systems`(店龄口径:口述「十来年」vs 文案「18年」,AI 出点子的数字基准用哪个) | fact | ask | — | 试点点子的事实准确性 | 强记试点设计时 |

---

## 归档

<!-- 变实了的移到这里,写一句它是怎么变实的 -->

| id | cell | 怎么变实的 |
|---|---|---|
| U-01 | `north_star.success_metric` | 波哥给了三条标准(半小时定一周/有新货/一年一条爆款保月费),L1-10 入账 |
| U-02 | `north_star.hard_constraints` | 两条红线+外包事故规矩入红线 v1;后续「材料不外传」并入,成红线 v2 |
| U-03 | `north_star.budget` | 波哥给量级底线(几百/月行,大几千掂量,几万免谈),L1-14 入账 |
| U-04 | `north_star.final_decider` | 波哥确认「这事我说了算」,假设转正 |
| U-06 | `current_state.actual_practice` | 波哥讲出上周一早会完整经过(9 点–11 点多,四步流程),L1-27 入账 |
| U-07 | `current_state.data_and_systems`(一家店的资料) | 波哥口述强记牛花粥店况(L1-24);剩余的往期链接转 U-22 跟进 |
| U-09 | `current_state.how_business_runs`(选题→出片流程) | Q1 答复+CSV 基本覆盖:周一定题并当场排期(谁拍哪天发),临时插单常有;拍摄执行细节不在 AI 范围,不再追 |
| U-10 | `current_state.how_business_runs`(周产量) | 波哥给数:一礼拜三十条上下(L1-25);与播放表对不上的口径问题转 U-23 |
| U-11 | `current_state.why_so` | 经 U-06 讲清机制(存货馊+临场想+无店况底账),综合成 🟡 推断入 L3,不硬问 |
| U-12 | `boundaries.needs_human_approval` | 早会「吵吵完我拍板」+红线④,答完:采纳=波哥早会点头,对外=人把关 |
| U-14 | `boundaries.in_out_of_scope`(基线) | 波哥确认「AI就管出点子,拍、剪、发还是我们自己人来」 |
| U-15 | `boundaries.human_only` | 多轮答复组合覆盖:拍剪发/拍板/对客/把关全是人,清单可填 |
| U-20 | `boundaries.in_out_of_scope`(扩范围) | 波哥确认「主打选题没变,热点、珍姐那摊子都是捎带」,默认转正 |
| U-21 | `current_state.key_roles`(珍姐与数据现状) | 波哥讲清:珍姐每周抖音后台截图→手动抄腾讯文档(L1-26);形态经 CSV 实证 |
