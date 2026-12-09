#!/usr/bin/env python3
"""生成《需要你提供的清单》。只用标准库。

    python tools/build_reading_list.py

数据来源:
  - 知识库/知识原子/*.md          每个来源是哪一行、它的原子被哪些手册引用
  - 知识库/原文/来源清单.tsv       人工整理的:这一行是什么、要不要买、要不要现在要

要紧程度按手册的引用算:
  A  它的原子有一句以上被 ask / talk / route / decide / context-table / question-bank 引用
  B  被别的手册引用
  C  还没有被任何手册引用——原文现在用不上,不列进要买的清单
"""

import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATOMS = ROOT / "知识库" / "知识原子"
CURATED = ROOT / "知识库" / "原文" / "来源清单.tsv"
OUT = ROOT / "知识库" / "原文" / "需要你提供的清单.md"

CORE = {"ask", "talk", "route", "decide", "context-table", "question-bank"}
PARTICLES = {"van", "von", "de", "der", "den", "del", "della", "di", "da", "le", "la", "dos", "das"}


def slug(text, max_words=8):
    t = unicodedata.normalize("NFKD", text.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    words = re.findall(r"[a-z0-9]+|[\u4e00-\u9fff\u3040-\u30ff]+", t)
    return "-".join(words[:max_words])


def title_slug(title):
    main = title.split(":")[0] if ":" in title and len(title.split(":")[0].split()) >= 2 else title
    return slug(main)


def surname(authors):
    first = re.split(r"\s*(?:&|,|等)\s*", authors)[0].strip()
    tokens = first.split()
    i = 0
    while i < len(tokens) - 1 and tokens[i].lower() in PARTICLES:
        i += 1
    return slug("-".join(tokens[: i + 1])) or "anon"


def collect_rows():
    """(领域, 序号) -> {source, atoms, core 引用数, 其他引用数}"""
    cited = {}
    for f in sorted((ROOT / "skills" / "context-builder" / "references").glob("*.md")):
        if f.name == "sources.md":
            continue
        text = f.read_text(encoding="utf-8")
        i = text.find("## 出处")
        for aid in re.findall(r"\bD\d-\d{2}\b", text[:i] if i >= 0 else text):
            cited.setdefault(aid, []).append(f.stem)

    rows = {}
    for f in sorted(ATOMS.glob("D*.md")):
        dom = f.stem[:2]
        seen = []
        for line in f.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\|\s*(D\d-\d+)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(\S+)\s*\|\s*(\S+)\s*\|", line)
            if not m:
                continue
            aid, _stmt, src, _typ, _grade = m.groups()
            if not src or "出处同" in src or "链接同" in src:
                continue
            if src not in seen:
                seen.append(src)
                rows[(dom, len(seen))] = {
                    "source": src, "atoms": [], "core": 0, "other": 0, "file": f.name,
                }
            row = rows[(dom, len(seen))]
            row["atoms"].append(aid)
            hs = cited.get(aid, [])
            if any(h in CORE for h in hs):
                row["core"] += 1
            elif hs:
                row["other"] += 1
    for row in rows.values():
        row["tier"] = "A" if row["core"] else ("B" if row["other"] else "C")
    return rows


def read_curated():
    entries, alias = [], {}
    for ln, line in enumerate(CURATED.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        if not re.fullmatch(r"D\d\|\d{2}", line[:5]):
            sys.exit(f"来源清单.tsv 第 {ln} 行不是以「D1|01」这样的行号开头")
        key = (line[:2], int(line[3:5]))
        cells = line[6:].split("|")
        if not cells or not cells[0]:
            sys.exit(f"来源清单.tsv 第 {ln} 行缺「怎么拿到」")
        if cells[0] == "暂时用不上":
            continue
        if cells[0] in {"免费", "仓库里有"}:
            alias[key] = ("free", cells[0], None)
        elif cells[0] == "同上":
            target = cells[1][:2] + "|" + cells[2]
            alias[key] = ("same", None, (target[:2], int(target[3:5])))
        else:
            get, kind, authors, title, year = cells[:5]
            edition = cells[5] if len(cells) > 5 and cells[5] else ""
            note = cells[6] if len(cells) > 6 and cells[6] else ""
            file = cells[7] if len(cells) > 7 and cells[7] else ""
            stem = file or f"{year}-{surname(authors)}-{title_slug(title)}"
            entries.append({
                "rows": [key], "get": get, "kind": kind, "authors": authors, "title": title,
                "year": year, "edition": edition, "note": note, "stem": stem,
            })
            alias[key] = ("entry", None, len(entries) - 1)
    for key, (typ, _x, target) in alias.items():
        if typ == "same":
            typ2, _y, idx = alias[target]
            if typ2 != "entry":
                sys.exit(f"来源清单.tsv:{key[0]}|{key[1]:02d} 的「同上」指到的不是一条完整的条目")
            entries[idx]["rows"].append(key)
    for e in entries:
        e["key"] = e["rows"][0]
    return entries, alias


def main():
    rows = collect_rows()
    entries, alias = read_curated()
    problems = []
    for e in entries:
        for key in e["rows"]:
            if key not in rows:
                problems.append(f"来源清单里有,原子表里没有这一行:{key[0]}|{key[1]:02d}")
            else:
                r = rows[key]
                e["core"] = e.get("core", 0) + r["core"]
                e["other"] = e.get("other", 0) + r["other"]
                e["tier"] = "A" if e["core"] else ("B" if e["other"] else "C")
                e.setdefault("atoms", []).extend(r["atoms"])
        if e["tier"] == "C":
            problems.append(f"{e['authors']}《{e['title']}》的原子还没被手册引用,不该列进要买的清单")
    unclassified = [k for k, r in rows.items() if r["tier"] != "C" and k not in alias]
    for k in unclassified:
        problems.append(f"这一行要紧,但来源清单里没归类:{k[0]}|{k[1]:02d} {rows[k]['source'][:70]}")
    stems = {}
    for e in entries:
        if e["stem"] in stems:
            problems.append(f"文件名重复:{e['stem']}（{e['authors']} / {stems[e['stem']]}）")
        stems[e["stem"]] = e["authors"]
    if problems:
        print("没通过:")
        for p in problems:
            print("  - " + p)
        return 1

    def weight(e):
        return (-e["core"], -e["core"] - e["other"], e["title"])

    books_a = sorted([e for e in entries if e["kind"] == "书" and e["get"] == "买" and e["tier"] == "A"], key=weight)
    books_b = sorted([e for e in entries if e["kind"] == "书" and e["get"] == "买" and e["tier"] == "B"], key=weight)
    standards = sorted([e for e in entries if e["kind"] == "标准" and e["get"] == "买"], key=weight)
    maybe = sorted([e for e in entries if e["get"] == "可能免费"], key=weight)
    papers = sorted([e for e in entries if e["kind"] == "论文" and e["get"] == "买"], key=weight)

    L = [
        "# 需要你提供的清单",
        "",
        "仓库里只放了许可允许公开再分发的原文,其余的要你来弄。这份清单是从 450 个来源里整理出来的:**要买的是哪些、先买哪些、哪些不用你找。**",
        "",
        "由 `tools/build_reading_list.py` 从 `来源清单.tsv` 生成;要改分类或加条目,改那个文件再重跑。",
        "",
        "- **要紧程度**按手册的引用算:A = 它的原子有一句以上被发问、说人话、未知分流、拍板、上下文表、问题库这六份手册引用;B = 被别的手册引用。A 里的排序也是按引用多少。",
        "- 「怎么拿到」是我的判断,没有逐个点开试过:标「可能免费」的先别买,点开书目里的链接看一眼。",
        "- 论文大多在付费期刊后面,单篇很贵。**论文不用现在买**:等要核对哪条原子时再弄那一条。",
        "",
        "## 怎么放",
        "",
        "放进本目录下的 `本地/`(这个目录不进仓库)。",
        "",
        "文件名:`年份-第一作者的姓-书名或论文题`,小写英文,空格换成连字符;中文的就写汉字。清单里每一项都给了现成的名字,**照着改名就行**。不改名也能用,告诉我一声,我来对。",
        "",
        "放好了说一句「书放好了」,剩下的(登记、核对原子、回填页码)我来。",
        "",
        f"## 第一批:{len(books_a)} 本书",
        "",
        "手册引用得最多的,按引用多少排。「手册引用」一栏是它的原子被六份常用手册引用的条数;大多数书只对应一两条做法,所以不用按顺序全买,挑你有空的看。",
        "",
        "| 书名 | 作者 | 年份·版次 | 存成 | 手册引用 | 备注 |",
        "|---|---|---|---|---|---|",
    ]
    for e in books_a:
        yd = e["year"] + ("·" + e["edition"] if e["edition"] else "")
        L.append(f"| {e['title']} | {e['authors']} | {yd} | `{e['stem']}` | {e['core']} | {e['note']} |")
    L += ["", f"## 第二批:{len(books_b)} 本书", "", "被别的手册引用的,等第一批看完再说。", "",
          "| 书名 | 作者 | 年份·版次 | 存成 | 备注 |", "|---|---|---|---|---|"]
    for e in books_b:
        yd = e["year"] + ("·" + e["edition"] if e["edition"] else "")
        L.append(f"| {e['title']} | {e['authors']} | {yd} | `{e['stem']}` | {e['note']} |")
    L += ["", f"## 标准:{len(standards)} 份", "",
          "ISO、IEC 的标准要花钱,而且都不便宜。要不要买看你想核对到哪一步:手册里用到它们的只有几条。中国的国标在国家标准全文公开系统上能在线看,不用买。", "",
          "| 标准 | 年份·版次 | 存成 | 手册引用 | 备注 |", "|---|---|---|---|---|"]
    for e in standards:
        yd = e["year"] + ("·" + e["edition"] if e["edition"] else "")
        L.append(f"| {e['title']} | {yd} | `{e['stem']}` | {e['core']} | {e['note']} |")
    L += ["", f"## 先别买:{len(maybe)} 项可能免费", "",
          "我记得有合法的免费全文(作者主页、学校论文库、工作论文版),但没逐个点开确认。先照书目里的链接看一眼,确实没有再买。", "",
          "| 是什么 | 作者 | 年份 | 存成 | 哪里可能有 |", "|---|---|---|---|---|"]
    for e in maybe:
        L.append(f"| {e['title']} | {e['authors']} | {e['year']} | `{e['stem']}` | {e['note']} |")
    L += ["", f"## 论文:{len(papers)} 篇,现在不用买", "",
          "都在付费期刊后面。要核对哪条原子时再弄那一篇;学校或公司的数据库一般都能下。", "",
          "| 论文 | 作者 | 年份·出处 | 存成 | 手册引用 |", "|---|---|---|---|---|"]
    for e in papers:
        yd = e["year"] + ("·" + e["edition"] if e["edition"] else "")
        L.append(f"| {e['title']} | {e['authors']} | {yd} | `{e['stem']}` | {e['core']} |")
    free = [k for k, r in rows.items() if r["tier"] != "C" and k in alias and alias[k][0] == "free"]
    L += ["", f"## 不用你找:{len(free)} 项", "",
          "这些是公开免费的,或者仓库里已经有了。以后要核对哪条,我自己去取。", "",
          "| 领域 | 来源 |", "|---|---|"]
    for k in sorted(free):
        text = re.sub(r"\[[^\]]*\]\([^)]*\)", "", rows[k]["source"])
        text = re.sub(r"https?://\S+", "", text).strip().rstrip(";；,， ")
        L.append(f"| {k[0]} | {text[:110]} |")
    rest = [k for k in sorted(rows) if rows[k]["tier"] == "C"]
    L += ["", f"## 暂时用不上:{len(rest)} 项", "",
          "它们的原子还没有被任何手册引用。原文现在放着也没处用,先不列。以后哪条进了手册,再把它挪到上面。", "",
          "| 领域 | 来源 |", "|---|---|"]
    for k in rest:
        text = re.sub(r"\[[^\]]*\]\([^)]*\)", "", rows[k]["source"])
        text = re.sub(r"https?://\S+", "", text).strip().rstrip(";；,， ")
        L.append(f"| {k[0]} | {text[:110]} |")
    L.append("")
    OUT.write_text("\n".join(L), encoding="utf-8")
    print(f"写入 {OUT.relative_to(ROOT).as_posix()}:第一批 {len(books_a)} 本,第二批 {len(books_b)} 本,"
          f"标准 {len(standards)} 份,可能免费 {len(maybe)},论文 {len(papers)},不用找 {len(free)},暂时用不上 {len(rest)}")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
