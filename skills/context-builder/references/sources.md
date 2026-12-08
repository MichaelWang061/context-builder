# 出处

本 skill 的方法都标了出处;正文是独立撰写的,不复制任何第三方 skill 的原文。

- 标 ★ 的出处对照过原文;其余是领域里的常见来源,没有逐条核对原文。
- 带链接的出处,链接在 2026 年 12 月核对过有效。

## 研究

| 出处 | 借了什么 |
|---|---|
| ★ Su & Cardie 2026,[Knowing but Not Showing](https://arxiv.org/abs/2605.25284) | 模型知道有歧义却照猜 → 每轮强制扫未知 |
| ★ Wang 等 2024,[Learning to Ask: When LLM Agents Meet Unclear Instruction](https://arxiv.org/abs/2409.00557) | 遇阻就问 |
| ★ Li 等 2025,[QuestBench](https://arxiv.org/abs/2503.22674);★ Choudhury 等 2025,[BED-LLM](https://arxiv.org/abs/2508.21184) | 先问解锁最多的;信息的价值在于它能改进决策 |
| ★ Qian 等 2024,[Tell Me More!](https://aclanthology.org/2024.acl-long.61) | 先列待确认清单,再问 |
| Howard 1966,[Information Value Theory](https://doi.org/10.1109/tssc.1966.300074) | 同上:信息的价值在于它能改进决策 |

## 工具与实现

| 出处 | 借了什么 |
|---|---|
| ★ [spec-kit](https://github.com/github/spec-kit) 的 `/clarify` | 逐类标状态;暂时不处理的标出来、不丢 |
| ★ superpowers 的 `brainstorming`(上游);★ [Gemini CLI 的 `ask_user`](https://geminicli.com/docs/tools/ask-user);★ `ask-questions-if-underspecified`(镜像);★ anthropics/skills 的 `discernment-nudge` | 先给选项会带偏人;题型;先自查;提示的分寸 |

## 书与经典

| 出处 | 借了什么 |
|---|---|
| Friga 2009;Conn & McLean 2019;Minto《金字塔原理》 | 问题陈述五要素;假设驱动的议题树;互斥穷尽 |
| Fitzpatrick 2013,《The Mom Test》 | 问过去的具体行为和数字 |
| Robertson《掌握需求过程》(Volere);Berry & Kamsties 2003,[歧义手册](https://cs.uwaterloo.ca/~dberry/handbook/ambiguityHandbook.pdf);Basili 等 1996 | 验收标准;弱语词;换视角阅读 |
| Bland & Osterwalder 2019;Moesta & Spiek(JTBD) | 最危险的假设先验;重建一次经过 |
| 大野耐一(五个为什么);Chesterton 1929;Argyris 1977,[双环学习](https://hbr.org/1977/09/double-loop-learning-in-organizations) | 栅栏由来;回到目标 |
| Stanier 2016,《The Coaching Habit》 | 「还有呢」;「真正的挑战是什么」 |
| Tversky & Kahneman 1974;Loftus & Palmer 1974,[诱导性措辞](https://labs.la.utexas.edu/gilden/files/2016/04/Loftus_Palmer.pdf) | 先让人独立说,选项和数字后给 |
| Bezos 2015 股东信 | 可逆的先做,不可逆的先问 |

## 本机 skill(只借理念,独立撰写)

grilling、wayfinder、dbs-goal、dbs-good-question、to-questionnaire、to-spec、brainstorming、domain-modeling、triage。
