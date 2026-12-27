#!/usr/bin/env python3
"""在夏夏动效库（xiaxia-motion-library）里查组件。

素材库位置（按优先级）：
  1. --lib 参数
  2. 环境变量 XIAXIA_LIB
  3. 从本脚本所在目录往上找 xiaxia-motion-library/（仓库根目录那份会被找到）
  4. 当前目录下的 xiaxia-motion-library/
1、2 是你明确指定的路径：里面没有 catalog.json 就直接报错，不会静默改用 3、4。

退出码：0 有结果；1 没找到；2 路径 / 期号等参数有问题。

还没克隆的话，在仓库根目录（或当前目录）执行：
  git clone --depth 1 https://github.com/xiaxia-motion/xiaxia-motion-library xiaxia-motion-library

用法（在本 skill 目录下跑）：
  python3 scripts/find_asset.py 导航
  python3 scripts/find_asset.py --note 37
  python3 scripts/find_asset.py --interactive 加载
  python3 scripts/find_asset.py --notes
  python3 scripts/find_asset.py --json 开关
  python3 scripts/find_asset.py --lib /path/to/xiaxia-motion-library 点赞
"""
from __future__ import annotations

import argparse
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.realpath(__file__))
LIB_NAME = "xiaxia-motion-library"
CLONE_URL = "https://github.com/xiaxia-motion/xiaxia-motion-library"


def default_lib_candidates() -> list[str]:
    """没指定 --lib / XIAXIA_LIB 时按顺序找：脚本所在目录起逐级往上，然后是当前目录。"""
    out: list[str] = []
    d = SCRIPT_DIR
    while True:
        out.append(os.path.join(d, LIB_NAME))
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    out.append(os.path.join(os.getcwd(), LIB_NAME))
    return out


def resolve_lib_dir(explicit: str | None = None) -> tuple[str | None, str | None]:
    """找到含 catalog.json 的 xiaxia-motion-library 目录。

    返回 (目录, 错误说明)。用户明确指定的路径（--lib 或 XIAXIA_LIB）无效时**直接报错**，
    不静默改用别的库——否则你以为搜的是自己指的库，其实搜的是另一份。
    """
    named = explicit or os.environ.get("XIAXIA_LIB")
    if named:
        if os.path.isfile(os.path.join(named, "catalog.json")):
            return os.path.abspath(named), None
        src = "--lib" if explicit else "环境变量 XIAXIA_LIB"
        return None, (
            f"{src} 指向的目录里没有 catalog.json：{named}\n"
            f"请检查路径（要指到 {LIB_NAME} 目录本身），或去掉 {src} 用默认位置。"
        )
    for path in default_lib_candidates():
        if os.path.isfile(os.path.join(path, "catalog.json")):
            return os.path.abspath(path), None
    return None, None


def load_catalog(lib_dir: str) -> list[dict]:
    with open(os.path.join(lib_dir, "catalog.json"), encoding="utf-8") as f:
        return json.load(f)


def note_title(lib_dir: str, n: int) -> str:
    path = os.path.join(lib_dir, "notes", f"note-{n:02d}.md")
    try:
        with open(path, encoding="utf-8") as f:
            return f.readline().strip().lstrip("# ").strip()
    except OSError:
        return ""


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="在夏夏动效库里按关键词 / 期号 / 是否可交互查组件")
    ap.add_argument("keywords", nargs="*", help="关键词；多个词需全部命中（匹配名称、编号、简介、实现方式、期名）")
    ap.add_argument("--note", type=int, help="只看第 N 期（1-37）")
    ap.add_argument("--interactive", action="store_true", help="只看可真实交互的组件")
    ap.add_argument("--notes", action="store_true", help="列出 37 期总览（期号、组数、可交互数、标题）")
    ap.add_argument("--limit", type=int, default=40, help="最多显示多少条（默认 40；0 表示不限）")
    ap.add_argument("--json", action="store_true", help="输出 JSON（便于程序继续处理）")
    ap.add_argument("--lib", help="xiaxia-motion-library 目录（默认取仓库根目录或环境变量 XIAXIA_LIB）")
    args = ap.parse_args(argv)

    lib_dir, lib_err = resolve_lib_dir(args.lib)
    if not lib_dir:
        print(
            lib_err
            or (
                f"找不到 {LIB_NAME}（目录里要有 catalog.json）。\n"
                f"请先克隆夏夏动效库（放到当前目录或仓库根目录）：\n"
                f"  git clone --depth 1 {CLONE_URL} {LIB_NAME}\n"
                f"或者用 --lib <路径> / 环境变量 XIAXIA_LIB 指向已有目录。"
            ),
            file=sys.stderr,
        )
        return 2

    try:
        items = load_catalog(lib_dir)
    except (OSError, ValueError) as e:
        print(f"读不到 {os.path.join(lib_dir, 'catalog.json')}：{e}", file=sys.stderr)
        return 2

    if args.notes:
        from collections import defaultdict

        by_note: dict[int, list[dict]] = defaultdict(list)
        for it in items:
            by_note[it["note"]].append(it)
        for n in sorted(by_note):
            xs = by_note[n]
            inter = sum(1 for x in xs if x.get("interaction"))
            print(f"{n:02d} | {len(xs):2d} 组（可交互 {inter:2d}） | {note_title(lib_dir, n)}")
        return 0

    notes_present = sorted({x["note"] for x in items})
    if args.note is not None and args.note not in notes_present:
        print(
            f"没有第 {args.note} 期；本库期号是 {notes_present[0]}~{notes_present[-1]}（用 --notes 看总览）。",
            file=sys.stderr,
        )
        return 2

    selected = items
    if args.note is not None:
        selected = [x for x in selected if x["note"] == args.note]
    if args.interactive:
        selected = [x for x in selected if x.get("interaction")]

    kws = [k.lower() for k in args.keywords if k.strip()]
    if kws:
        titles = {n: note_title(lib_dir, n).lower() for n in {x["note"] for x in selected}}

        def rank(x: dict) -> int | None:
            # 全部关键词都要命中；0=名称/编号命中，1=简介命中，2=实现方式/期名命中
            # 不含 tools（几乎每条都写键盘/触屏，会淹没结果）
            name = f"{x.get('id', '')} {x.get('name', '')}".lower()
            summary = str(x.get("summary", "")).lower()
            other = f"{x.get('implementation', '')} {titles.get(x['note'], '')}".lower()
            if not all(k in name + " " + summary + " " + other for k in kws):
                return None
            if any(k in name for k in kws):
                return 0
            if any(k in summary for k in kws):
                return 1
            return 2

        ranked = [(rank(x), x) for x in selected]
        ranked = [p for p in ranked if p[0] is not None]
        ranked.sort(key=lambda p: (p[0], p[1]["note"], p[1]["id"]))
        selected = [x for _, x in ranked]
    else:
        selected = sorted(selected, key=lambda x: (x["note"], x["id"]))

    total = len(selected)
    if args.limit and total > args.limit:
        selected = selected[: args.limit]

    if not selected:
        # 文本和 JSON 两种模式都用退出码 1 表示"没找到"，方便脚本判断
        print("[]" if args.json else "没找到。可以放宽关键词，或先用 --notes 看 37 期总览。")
        return 1

    if args.json:
        print(json.dumps(selected, ensure_ascii=False, indent=2))
        return 0

    for x in selected:
        flag = "可交互" if x.get("interaction") else "仅演示"
        print(f"第{x['note']:02d}期 | {x['id']} | {x['name']} | {flag} | {x['zip']} | {x['notePage']}")
    if total > len(selected):
        print(f"……共 {total} 条，只显示前 {len(selected)} 条（--limit 0 看全部）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
