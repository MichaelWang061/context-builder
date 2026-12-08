# 打点 · <项目名>

> 每轮一行,在自评那一步记。版图末尾的自评,从这一行来。
> 这个文件是给自己改进用的,建议加进 `.gitignore`。

| round | date | registered | looked_up | resolved_by_lookup | assumed | overturned | asked | answered | wasted | reasked |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | | | |

- `registered`:这一轮登记簿新增几条未知
- `looked_up`:其中走去「查」的有几条
- `resolved_by_lookup`:靠查变实的几条
- `assumed`:假设先行几个
- `overturned`:其中被推翻的几个
- `asked`:这一轮问了几问
- `answered`:人答了几问
- `wasted`:答了但没改变任何后续动作的几问
- `reasked`:问了其实已有答案的几问。应为 0

## 四个指标(累计)

| 指标 | 算法 | 累计 | 读数说明什么 |
|---|---|---|---|
| 问而不改率 | `wasted` / `answered` | | 高 = 浪费人的时间 |
| 猜错率 | `overturned` / `assumed` | | 高 = 该问没问 |
| 自查解决占比 | `resolved_by_lookup` / `registered` | | 高 = 没把能查的丢给人 |
| 重问率 | `reasked` / `asked` | | 应为 0 |
