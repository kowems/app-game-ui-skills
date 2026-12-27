#!/usr/bin/env bash
# 把 app-ui / game-ui 打成 zip（SKILL.md 在压缩包根目录），用于豆包工作客户端「上传技能」。
# 打包前会按豆包技能规范做基本检查：description ≤ 300 字、引用的文件都在技能文件夹内、体积不超限。
# 用法：./pack.sh [输出目录]     默认输出到 ./dist/
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT_DIR="${1:-$REPO_DIR/dist}"

python3 -I - "$REPO_DIR" "$OUT_DIR" <<'PY'
import os
import re
import sys
import zipfile

REPO, OUT = sys.argv[1], sys.argv[2]
MAX_DESC = 300                      # 豆包技能规范：description 不超过 300 字
MAX_ENTRY_BYTES = 2 * 1024 * 1024   # 单文件 ≤ 2 MB
MAX_TOTAL_BYTES = 16 * 1024 * 1024  # 整包 ≤ 16 MB
MAX_ENTRIES = 1024
SKIP_DIRS = {"__pycache__", ".git"}
SKIP_FILES = {".DS_Store"}


def fail(msg):
    print("打包失败：" + msg, file=sys.stderr)
    raise SystemExit(1)


def check_links(name, root, md_path):
    """Markdown 里的相对链接必须指向技能文件夹里真实存在的文件（豆包要求引用文件随包交付）。"""
    root_real = os.path.realpath(root)
    rel = os.path.relpath(md_path, root)
    text = open(md_path, encoding="utf-8").read()
    for target in re.findall(r"\]\(([^)]+)\)", text):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        resolved = os.path.realpath(os.path.join(os.path.dirname(md_path), target))
        if not (resolved == root_real or resolved.startswith(root_real + os.sep)):
            fail(f"{name}: {rel} 里的链接指向技能文件夹外：{target}")
        if not os.path.exists(resolved):
            fail(f"{name}: {rel} 里的链接文件不存在：{target}")


def pack(name):
    root = os.path.join(REPO, "skills", name)
    skill_md = os.path.join(root, "SKILL.md")
    if not os.path.isfile(skill_md):
        fail(f"找不到 {name}/SKILL.md")
    text = open(skill_md, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        fail(f"{name}/SKILL.md 开头没有 YAML frontmatter")
    fm = m.group(1)
    nm = re.search(r"^name:\s*(\S.*?)\s*$", fm, re.M)
    ds = re.search(r"^description:\s*(.+?)\s*$", fm, re.M)
    if not nm or nm.group(1) != name:
        fail(f"{name}: frontmatter 的 name（{nm.group(1) if nm else '缺失'}）跟文件夹名不一致")
    if not ds or not ds.group(1).strip():
        fail(f"{name}: frontmatter 缺少 description")
    desc = ds.group(1).strip()
    if len(desc) > MAX_DESC:
        fail(f"{name}: description 有 {len(desc)} 字，超过豆包上限 {MAX_DESC} 字")

    files = []
    for dirpath, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for f in sorted(names):
            if f in SKIP_FILES or f.endswith(".pyc"):
                continue
            full = os.path.join(dirpath, f)
            files.append((full, os.path.relpath(full, root)))
            if f.endswith(".md"):
                check_links(name, root, full)
    if len(files) > MAX_ENTRIES:
        fail(f"{name}: {len(files)} 个文件，超过上限 {MAX_ENTRIES}")

    os.makedirs(OUT, exist_ok=True)
    zpath = os.path.join(OUT, name + ".zip")
    total = 0
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for full, rel in files:
            size = os.path.getsize(full)
            if size > MAX_ENTRY_BYTES:
                fail(f"{name}: 单文件超过 2 MB：{rel}")
            total += size
            z.write(full, rel.replace(os.sep, "/"))
    if total > MAX_TOTAL_BYTES or os.path.getsize(zpath) > MAX_TOTAL_BYTES:
        fail(f"{name}: 整包解压后 {total} 字节，超过上限 16 MB")
    print(f"已打包 {zpath}（{len(files)} 个文件，{os.path.getsize(zpath)} 字节，description {len(desc)} 字）")


for skill_name in ("app-ui", "game-ui"):
    pack(skill_name)
PY
