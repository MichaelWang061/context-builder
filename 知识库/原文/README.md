# 原文

书、论文、标准的全文。**给人读,也给提炼知识原子的过程用;agent 运行时不读这里。** 一本三百页的书读进上下文,就是这套 skill 要避免的那种过载。

## 三个去处

| 原文是什么 | 放哪 | 进不进仓库 |
|---|---|---|
| 许可允许公开再分发:开放论文、官方公开文件、作者免费放出的书 | 本目录 | 进 |
| 能下载,但许可限制再分发:多数期刊论文、书摘、机构文件 | 不放文件,只在下面「只有链接」里列链接和我们写的卡片 | 不进 |
| 要购买的书和标准 | `本地/` | 不进(`.gitignore` 里排除了) |

## 本目录里的文件

| 文件 | 是什么 | 许可 | 对应原子 |
|---|---|---|---|
| `2022-argyle-out-of-one-many-arxiv-2209.06899.pdf` | Argyle 等,Out of One, Many: Using Language Models to Simulate Human Samples | CC BY-SA 4.0 | D5-50 |
| `2025-zadenoori-llm-for-re-slr-arxiv-2509.11446.pdf` | Zadenoori 等,LLMs for Requirements Engineering: A Systematic Literature Review | CC BY-NC-ND 4.0 | D1-42, D1-43 |
| `2024-schroeder-llm-in-qualitative-research-arxiv-2410.07362.pdf` | Schroeder 等,LLMs in Qualitative Research: Uses, Tensions, and Intentions | CC BY 4.0 | D5-51 |
| `2024-eu-ai-act-regulation-2024-1689.md` | 欧盟《人工智能法案》全文(Regulation (EU) 2024/1689),EUR-Lex 官方正文 | 欧盟官方文件,转载须注明来源:© European Union, http://eur-lex.europa.eu | D1-59, D1-60, D6-70, D6-71, D9-31, D9-32, D9-33 |

这些文件不在仓库 MIT 许可的范围里,各自的许可如上。原样存放,不改内容。

## 只有链接

下面这些查到了、也读过了,但没查到再分发许可,所以仓库里不放文件。要用原文,照链接自己取;买了的书放进 `本地/`。

| 是什么 | 在哪拿 | 对应原子 |
|---|---|---|
| Wang 等,LLMs that replace human participants can harmfully misportray and flatten identity groups(Nature Machine Intelligence;arXiv 2402.01908,CC BY 4.0。文件 17 MB,为免仓库过大只放链接) | https://arxiv.org/abs/2402.01908 | D5-51 |
| Flanagan,The Critical Incident Technique,Psychological Bulletin 51(4),1954 | https://www.apa.org/pubs/databases/psycinfo/cit-article.pdf | D4-44 |
| Chambers,Rural Development: Putting the Last First 相关;RRA/PRA 论文 | 见 D4 原子的出处栏 | D4-25 到 D4-28 |
| Schuman & Presser,Response Effects in Surveys,1974(书) | 见 D5 原子的出处栏 | D5-01, D5-11 |
| Flyvbjerg,Five Misunderstandings About Case-study Research | 见 D4 原子的出处栏 | D4-36, D4-37 |
| Kunz & Rittel,Issues as Elements of Issue Information Systems,1970(working paper) | 见 D2 原子的出处栏 | D2-10, D2-11 |
| Zave & Jackson,Classification of Research Efforts in Requirements Engineering | 见 D1 原子的出处栏 | D1-46, D1-48 |
| Kepner & Tregoe,The New Rational Manager 前两章(书摘) | 见 D2 原子的出处栏 | D2-17 |
| ICF Core Competencies(© International Coaching Federation) | https://coachingfederation.org/competencies | D5-22, D5-25 |

## 要你提供的

哪些要买、先买哪些、怎么命名,见 [需要你提供的清单.md](需要你提供的清单.md)(由 `tools/build_reading_list.py` 从 [来源清单.tsv](来源清单.tsv) 生成)。买好的放进 `本地/`。

## 怎么用原文

1. **要给某条原子补页码或核对原话时才打开。** 从 `../书目与阅读指引.md` 找到条目,再找到文件。
2. 一章一个会话地读,读完把要点写成自己带的**带页码的要点索引**(放在 `方法卡/` 或原子文件里),下次不用再读全文。
3. 不把原文整份读进正在干活的 agent。
