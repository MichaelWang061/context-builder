#!/usr/bin/env python3
"""提交前检查。只用标准库。

    python tools/check.py

查什么:
  1. 宪法 SKILL.md 正文不超过上限(不含空白的字符数,不算 frontmatter)
  2. 手册里引的原子编号都存在;正文引了的,「出处」一节也列了
  3. 知识原子格式:id 连续、七列、类型和书目等级合法、出处不为空
  4. 文件之间没有断链;宪法路由表列全了每份手册
  5. skill、知识库、tools 里没有绝对路径,没有个人路径
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "context-builder"
REFS = SKILL / "references"
ATOMS = ROOT / "知识库" / "知识原子"
SKILL_CHARS_MAX = 3000

TYPES = {"原则", "方法", "证据", "反例", "警示"}
GRADES = {"A", "B", "C"}
PATH_PATTERNS = [
    re.compile(r"[A-Za-z]:[\\/][A-Za-z_]"),
    re.compile(r"/(Users|home|root)/"),
    re.compile(r"AppData"),
]

errors = []
warnings = []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def tight(s):
    return re.sub(r"\s", "", s)


def strip_frontmatter(text):
    m = re.match(r"---\n.*?\n---\n", text, re.S)
    return text[m.end():] if m else text


def rel(p):
    return p.relative_to(ROOT).as_posix()


def md_files():
    """要查的范围:skill、知识库、tools。docs 和 examples 是记录,引用的是当时的临时路径,不查。"""
    for base in (SKILL, ROOT / "知识库", ROOT / "tools"):
        for p in sorted(base.rglob("*.md")):
            if "本地" in p.parts:
                continue
            yield p


# 1. 宪法长度
def check_skill_length():
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    n = len(tight(strip_frontmatter(text)))
    print(f"宪法正文 {n} 字(不含空白,不算 frontmatter),上限 {SKILL_CHARS_MAX}")
    if n > SKILL_CHARS_MAX:
        err(f"宪法 {n} 字,超过上限 {SKILL_CHARS_MAX}")


# 3. 原子格式
def check_atoms():
    ids = {}
    per_file = {}
    for f in sorted(ATOMS.glob("D*.md")):
        rows = []
        for ln, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if not re.match(r"\|\s*D\d-\d+", line):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) != 7:
                err(f"{rel(f)}:{ln} 列数 {len(cells)},应为 7")
                continue
            aid, _stmt, source, typ, grade, _content, _used = cells
            if not re.fullmatch(r"D\d-\d{2}", aid):
                err(f"{rel(f)}:{ln} 编号格式不对:{aid}")
            if aid in ids:
                err(f"原子编号重复:{aid}")
            if not source:
                err(f"{aid} 出处为空")
            if typ not in TYPES:
                err(f"{aid} 类型「{typ}」不合法")
            if grade not in GRADES:
                err(f"{aid} 书目等级「{grade}」不合法")
            ids[aid] = f
            rows.append(aid)
        prefix = f.stem[:2]
        nums = [int(a.split("-")[1]) for a in rows]
        if rows and nums != list(range(1, len(rows) + 1)):
            err(f"{rel(f)} 编号不连续")
        if rows and any(not a.startswith(prefix) for a in rows):
            err(f"{rel(f)} 里有不属于 {prefix} 的编号")
        per_file[f.stem] = len(rows)
    for name, n in per_file.items():
        print(f"  {name}: {n} 条")
    print(f"原子共 {len(ids)} 条")
    return ids


# 2. 手册引用
def check_handbooks(ids):
    used = set()
    for f in sorted(REFS.glob("*.md")):
        text = f.read_text(encoding="utf-8")
        if f.name in {"sources.md", "feedback-log.md"}:
            continue
        for heading in ("## 什么时候读", "## 操作原语", "## 怎么追问", "## 别这样", "## 出处"):
            if heading not in text:
                err(f"{rel(f)} 缺「{heading}」")
        i = text.find("## 出处")
        body, src = (text[:i], text[i:]) if i >= 0 else (text, "")
        in_body = set(re.findall(r"D\d-\d{2}", body))
        in_src = set(re.findall(r"D\d-\d{2}", src))
        for aid in sorted(in_body | in_src):
            if aid not in ids:
                err(f"{rel(f)} 引了不存在的原子 {aid}")
        for aid in sorted(in_body - in_src):
            err(f"{rel(f)} 正文引了 {aid},「出处」没列")
        for aid in sorted(in_src - in_body):
            warn(f"{rel(f)} 「出处」列了 {aid},正文没引")
        used |= in_body
        n = len(tight(body))
        print(f"  {f.name}: 正文 {n} 字,引 {len(in_body)} 条原子")
    unused = sorted(set(ids) - used)
    print(f"被手册引用的原子 {len(used)} 条,没被引用 {len(unused)} 条")
    return unused


# 4. 断链与路由表
def check_links():
    skill_text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    for f in REFS.glob("*.md"):
        if f.name not in skill_text:
            err(f"宪法的路由表没列 {f.name}")
    for f in md_files():
        text = f.read_text(encoding="utf-8")
        for target in re.findall(r"`([\w\-./]+\.(?:md|py))`", text):
            if target.startswith("context/"):
                continue  # 项目里的运行时文件,不在仓库里
            if "/" in target:
                candidates = [f.parent / target, ROOT / target, SKILL / target, SKILL.parent / target]
            else:
                candidates = [f.parent / target, SKILL / target, REFS / target,
                              SKILL / "templates" / target, ROOT / "tools" / target]
            if not any(c.exists() for c in candidates):
                err(f"{rel(f)} 指到不存在的文件:{target}")
        for target in re.findall(r"\]\(([^)#\s]+\.md)\)", text):
            if target.startswith("http"):
                continue
            if not (f.parent / target).exists():
                err(f"{rel(f)} 链接断开:{target}")


# 5. 路径
def check_paths():
    for f in md_files():
        text = f.read_text(encoding="utf-8")
        for pat in PATH_PATTERNS:
            m = pat.search(text)
            if m:
                err(f"{rel(f)} 有绝对或个人路径:「{m.group(0)}」")
        for line_no, line in enumerate(text.splitlines(), 1):
            if "天一" in line:
                err(f"{rel(f)}:{line_no} 出现人名")


def main():
    check_skill_length()
    ids = check_atoms()
    print("手册:")
    unused = check_handbooks(ids)
    check_links()
    check_paths()
    for w in warnings:
        print(f"  提醒: {w}")
    if unused:
        print("  没被引用的原子(不算错,留给以后): " + " ".join(unused))
    if errors:
        print(f"\n没通过,{len(errors)} 处:")
        for e in errors:
            print("  - " + e)
        return 1
    print("\n全部通过")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
