# references/ 审计报告

2026-12-11。目的:16 份参考文档太多、有重复、语言晦涩。这份报告盘点逻辑、指出重复、给出收拢方案,供照着改。

## 1. 怎么变成 16 份的

四层重构时按「功能」拆成 13 份手册,各自独立写成,之后加了 feedback-log。功能拆分有个毛病:一条规则横跨多个场景,就在多份里各写一遍,从没做过跨文件去重。

## 2. 重复的实况

| 规则 | 出现在几份 | 哪几份 |
|---|---|---|
| 亮表 | 6 | ask、context-table、hosts、narrow、start、talk |
| 不猜 | 4 | ask、hosts、route、start |
| 假设先行 | 4 | ask、context-table、route、talk |
| 往上追一层 | 4 | ask、explore、question-bank、start |
| 原话 / 事实分开记 | 4 | ask、context-table、start、tacit |
| 不标推荐 | 3 | ask、decide、hosts |
| 选项对称 | 3 | ask、decide、hosts |
| 先让他独立说 | 2 | ask、decide |
| 数值题不给参考数 | 2 | ask、hosts |

整段重复的组:

- **explore.md 与 question-bank.md**:「往上追一层」两边是同一批问句。
- **decide.md 与 question-bank.md**:谁拍板、红线、预算、收窄拍板四节,两边各写一遍。
- **ask.md 与 talk.md**:消息骨架、亮表两块两边都讲。
- **risk.md 与 ai-boundary.md**:「验证要人在位」「能力边界一件一件试」两边都有。

## 3. 三类问题

1. **规则重复**,违反「一条规则只住一层」。改一处要改五六处,以后必然改漏。
2. **职能重叠的组**:上面四组,合并后少 4 份。
3. **语言晦涩**:指令体 + 〔编号〕 + 内部叫法 + 英文标签(assume / probe / AI 能接)。对 agent 有效,人读不懂。

## 4. 收拢方案(推荐 B)

按**项目级诊断树**重排成 5 份手册 + 宪法 + 模板,一条规则只住一份:

| 新文件 | 吸收现在的 | 装什么 |
|---|---|---|
| `start.md` 进场与树 | start + explore + question-bank 的冷启动三题 | 两种入口(空白 / 已有项目)、场景定位三题、树的四层各怎么问 |
| `ask.md` 发问 | ask + question-bank 的问句库 | 五段问块、题型、排序节流、自检 + 现成问句(按格索引) |
| `context.md` 记 | context-table + route + narrow | 四个格子、登记簿、分流、入账、版图、四指标 |
| `talk.md` 说人话 | talk + hosts | 内部叫法对照表、语气数字 + 弹窗通道 |
| `boundary.md` 边界 | ai-boundary + risk + decide | 哪段 AI 能接、落地风险、拍板与红线 |
| `sources.md`、`feedback-log.md` | 保留不动 | 出处、反馈记录 |

去重的写法:「不标推荐、不猜、先独立说、数值题不给参考数」这组只在 ask.md 写一遍,其余地方写「见 ask.md」;亮表只在 start.md 写结构、ask.md 写怎么用。

另外两个方案:

- **A 最小**:只留 ask + context 两份,其余砍掉。激进,树的每层问法会没地方放,不建议现在做。
- **C 只去重不合并**:保持 13 份的骨架,把重复段落删掉、互相引用。工作量大,而且结构还是按功能分的,治标。

## 5. SKILL.md 的调用状态

Agent Skills 协议(agentskills.io)分三个阶段:

1. **发现**:agent 扫描 skills 目录,**只读 frontmatter 的 name + description**(几十个字),决定要不要激活。description 是门面——写不好,skill 根本不会被调用。
2. **激活**:SKILL.md 正文一次性读进会话。这是每会话一次的固定成本,所以宪法必须短(现在 1,648 字)。
3. **按需**:references/ 默认不读,SKILL.md 点名哪份才读哪份(渐进披露);templates/ 是数据文件,复制进项目,不读。

所以手册越多、点得越多,上下文越贵——这是要收拢的真正理由。

## 6. 语言怎么改

- 每份开头加一两句人话,说清这份管什么、什么时候用。
- 「别这样」统一写成反例:「比如『这个 AI 能做吗』——要拆成读 / 分 / 回 / 定再答」。
- 英文标签给一次中文:A I 能接 / 必须你来、assume(先按默认办)、probe(小步试)。
- 每个手册标题用动宾短语:进场、发问、记、说人话、边界。


## 执行记录

2026-12-11 已按方案 B 收拢:references/ 从 16 份并为 7 份(start / ask / context / talk / boundary + sources / feedback-log),九份旧手册删除(git 历史里还在)。每条规则只住一份:给选项的规矩只在 ask,摆选项要定什么只在 boundary,入账只在 context,树各层问法只在 start,说人话和通道只在 talk。
