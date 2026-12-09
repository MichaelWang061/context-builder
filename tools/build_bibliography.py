#!/usr/bin/env python3
"""从知识原子生成《书目与阅读指引》。只用标准库。

    python tools/build_bibliography.py

每个领域一张表:出处、有几条原子、原子编号、原文在哪。「原文在哪」是按链接和关键词猜的,
标「需购买」「公开在线」只是提示,以你打开链接看到的为准。
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATOMS = ROOT / "知识库" / "知识原子"
OUT = ROOT / "知识库" / "书目与阅读指引.md"
ORIGINALS = ROOT / "知识库" / "原文"

PRIORITY = [
    ("D5", "提问与对话", ["D5-01", "D5-16", "D5-23", "D5-35", "D5-39"]),
    ("D4", "访谈田野方法与产品发现", ["D4-17", "D4-25", "D4-30", "D4-44"]),
    ("D3", "隐性知识与知识获取", ["D3-15", "D3-21", "D3-22", "D3-29"]),
    ("D2", "问题定义与拆解", ["D2-19", "D2-25", "D2-51"]),
    ("D7", "决策度量与验证", ["D7-01", "D7-29", "D7-27"]),
    ("D1", "需求工程与业务分析", ["D1-06", "D1-18", "D1-36"]),
    ("D6", "沟通决策辅助与人机信任", ["D6-01", "D6-10", "D6-34"]),
    ("D8", "AI能力人机分工与落地", ["D8-02", "D8-06", "D8-18", "D8-23"]),
    ("D9", "上下文工程治理与知识建模", ["D9-21", "D9-53"]),
]


def where_is(source, local_files):
    for f in local_files:
        stem = f.stem
        arxiv = re.search(r"arxiv-(\d{4}\.\d{4,5})", stem)
        if arxiv and arxiv.group(1) in source:
            return f"仓库里有:`原文/{f.name}`"
        if "eu-ai-act" in stem and ("AI Act" in source or "Artificial Intelligence Act" in source):
            return f"仓库里有:`原文/{f.name}`"
    url = re.search(r"https?://\S+", source)
    u = url.group(0).lower() if url else ""
    if "arxiv.org" in u or any(k in u for k in (".gov/", "europa.eu", "eur-lex", ".edu/", "ssrn.com", "semanticscholar")):
        return "公开,在线读"
    if "iso.org" in u or "iec.ch" in u or re.search(r"(ISO|IEC|IEEE|GB)", source):
        return "标准,需购买"
    if any(k in u for k in ("amazon.", "penguinrandomhouse", "harpercollins", "barnesandnoble", "microsoftpressstore",
                            "shop.", "store/")):
        return "需购买"
    return "见链接"


def main():
    local_files = sorted(p for p in ORIGINALS.iterdir() if p.suffix in {".pdf", ".md"} and p.name != "README.md")
    lines = [
        "# 书目与阅读指引",
        "",
        "",
        "- **书目核实过**(A 打开过原始页面,B 可靠二手,C 存疑);**内容没有逐字对过原文**——每条原子的一句话是凭已有知识概括的。要引用到页码,先打开原文。",
        "- 「原文在哪」是按链接猜的提示。仓库里的文件及其许可见 `原文/README.md`。",
        "- 想读原文又不知从哪开始,读下面「先读这些」。",
        "",
        "## 先读这些",
        "",
        "每个领域挑几条最影响这个 skill 做法的原子;顺着原子编号回表里找出处。",
        "",
        "| 领域 | 原子 | 读它是为了弄清 |",
        "|---|---|---|",
    ]
    reasons = {
        "D5": "为什么先让人自己说、为什么不给参考数、往上追一层、同意的程度",
        "D4": "为什么问上一次、问到什么程度为止、回忆为什么不可靠",
        "D3": "为什么「为什么」不可信、怎么按时间线追问、直觉什么时候可信",
        "D2": "诊断、方针、行动;说的和做的;参考类预测",
        "D7": "什么值得问;先定域再分流;预估为什么偏乐观",
        "D1": "填什么算填好;一条需求的质检清单;他觉得理所当然的期待",
        "D6": "回述;把选择交给人;知识的诅咒",
        "D8": "预测和判断;能力边界是锯齿状的;四个环节定档;人当兜底的代价",
        "D9": "渐进披露;致命三连",
    }
    for code, name, ids in PRIORITY:
        lines.append(f"| {code} {name} | {' '.join(ids)} | {reasons[code]} |")

    total = 0
    for f in sorted(ATOMS.glob("D*.md")):
        text = f.read_text(encoding="utf-8")
        title = text.splitlines()[0].lstrip("# ").strip()
        sources = {}
        grades = {}
        for line in text.splitlines():
            m = re.match(r"\|\s*(D\d-\d+)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(\S+)\s*\|\s*(\S+)\s*\|", line)
            if not m:
                continue
            aid, _stmt, src, _typ, grade = m.groups()
            if not src or "出处同" in src or "链接同" in src:
                continue
            sources.setdefault(src, []).append(aid)
            grades.setdefault(src, set()).add(grade)
        total += sum(len(v) for v in sources.values())
        lines += ["", f"## {title}", "", f"{len(sources)} 个来源。完整的一行(含存疑标注)在 `知识原子/{f.name}`。", "",
                  "| 出处 | 核实 | 原子 | 原文在哪 |", "|---|---|---|---|"]
        for src, ids in sources.items():
            g = "/".join(sorted(grades[src]))
            src_cell = src.replace("|", "/")
            lines.append(f"| {src_cell} | {g} | {' '.join(ids)} | {where_is(src, local_files)} |")
    lines += ["", f"合计 {total} 条原子有独立出处(写了「出处同上一条」的没重复计)。", ""]
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"写入 {OUT.relative_to(ROOT).as_posix()},{len(lines)} 行")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
