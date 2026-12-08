# 样例

这里是两个完整跑过的例子,都是虚构的。它们是冒烟测试的第 3 遍,用的就是进仓的这一版 skill。

| 例子 | 场景 |
|---|---|
| [`cross-border-after-sales/`](cross-border-after-sales) | 跨境电商售后公司,想让 AI 先过一遍工单 |
| [`local-life-short-video/`](local-life-short-video) | 本地生活探店短视频工作室,想让 AI 出选题 |

每个例子的结构一样:

```
README.md        场景、怎么跑的、这一遍的结果
hidden-facts.md  客户手里的事实表(搭建方看不到)
transcript.md    四条来往消息,按先后;最后是客户叫停时交出的版图
project/         客户的项目文件夹:公开简介、他后来给的材料、AI 建起来的 context/
review.md        独立评审,按九项清单逐条打分
```

怎么看:

1. 先看 `transcript.md` 里搭建方发的第一条消息。它先说「我确定的是什么、猜的是什么、还不知道什么」,再提问。
2. 再看 `project/context/`。客户答完之后,他的原话怎么进了表、怎么带了出处,哪些格子还是猜的,都在里面。
3. 最后看 `review.md`。哪里没过,评审会直接写出来。

人物、公司、数据都是编的。客户由一个 AI 会话扮演,手里拿着一份搭建方看不到的事实表;搭建方由另一个 AI 会话担任,只看得到开场白和公开简介。测试怎么做的、前两遍为什么没过,见 [`docs/smoke-test.md`](../docs/smoke-test.md)。
