#!/usr/bin/env bash
# 把 app-ui / game-ui 两个 skill 软链到全局 skills 目录，并拉起配套的夏夏动效库。
# 可设环境变量：
#   CLAUDE_SKILLS_DIR  全局 skills 目录（默认 ~/.claude/skills）
#   XIAXIA_LIB         已有的 xiaxia-motion-library 目录（默认 <本仓库>/xiaxia-motion-library）
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_DIR="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
LIB_DIR="${XIAXIA_LIB:-$REPO_DIR/xiaxia-motion-library}"
LIB_URL="https://github.com/xiaxia-motion/xiaxia-motion-library"

mkdir -p "$SKILLS_DIR"

for name in app-ui game-ui; do
  src="$REPO_DIR/skills/$name"
  dst="$SKILLS_DIR/$name"
  if [ -e "$dst" ] && [ ! -L "$dst" ]; then
    echo "跳过 ${dst}：已存在同名实体目录（不是快捷方式）。请先手动挪走或删除再重跑。"
    continue
  fi
  ln -sfn "$src" "$dst"
  echo "已安装 skill：$dst -> $src"
done

if [ -f "$LIB_DIR/catalog.json" ]; then
  echo "配套素材库已就位：$LIB_DIR"
elif [ "$LIB_DIR" = "$REPO_DIR/xiaxia-motion-library" ]; then
  echo "正在克隆配套素材库到 ${LIB_DIR}（约 83 MB，网络不稳会自动重试）..."
  cloned=0
  for attempt in 1 2 3; do
    if git clone --depth 1 "$LIB_URL" "$LIB_DIR"; then
      cloned=1
      break
    fi
    rm -rf "$LIB_DIR"
    if [ "$attempt" -lt 3 ]; then
      echo "第 ${attempt} 次克隆失败，3 秒后重试..." >&2
      sleep 3
    fi
  done
  if [ "$cloned" != 1 ]; then
    echo "素材库没拉下来。稍后在仓库根目录手动执行：" >&2
    echo "  git clone --depth 1 $LIB_URL xiaxia-motion-library" >&2
  fi
else
  echo "提示：XIAXIA_LIB=$LIB_DIR 里没找到 catalog.json，检索脚本会读不到素材库，请检查路径。" >&2
fi

if [ -f "$LIB_DIR/catalog.json" ]; then
  echo
  echo "验证检索脚本（列出最后 3 期）："
  python3 "$REPO_DIR/skills/find_asset.py" --lib "$LIB_DIR" --notes | tail -3
fi

echo
echo "新开一个 Claude Code 会话即可使用 app-ui / game-ui。"
