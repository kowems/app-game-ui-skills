# APP UI & 游戏 UI Skills

给 Claude Code（以及其他支持 `SKILL.md` 的 AI 编程助手）用的两个界面制作 skill，外加一个检索配套动效素材库的小脚本。

- 做 APP / H5 / 小程序 / 后台界面 → **`app-ui`**
- 做游戏 HUD / 菜单 / 暂停 / 结算 / 背包 / 商店界面 → **`game-ui`**

两个 skill 会带着 AI 走完整流程：先看清项目、定一套视觉风格和配色字号 → 挑 1~2 个现成控件 / 动效 / 素材（先查配套的夏夏动效库，没有再按场景查调研过的候选库）→ 按硬规则落地（触控尺寸、安全区、对比度、状态反馈、手柄焦点、分辨率缩放、可读性）→ 核对商用许可 → 自检与交付。

配套素材：[xiaxia-motion-library](https://github.com/xiaxia-motion/xiaxia-motion-library)（夏夏动效库：37 期、352 组网页动效 / UI 控件源码，其中 255 组可真实交互，MIT）。

## 里面有什么

| 路径 | 内容 |
| :--- | :--- |
| `skills/app-ui/SKILL.md` | APP UI 工作流程 6 步：看项目 → 定视觉方向 → 挑控件 / 素材（夏夏 → 候选库 → 自己写）→ 排版与反馈规则 → 许可 → 自检交付 |
| `skills/app-ui/references/xiaxia-controls.md` | 夏夏库控件总表、API 速查、每期款名、接入模板 |
| `skills/app-ui/references/layout-and-feedback.md` | 触控 / 安全区 / 对比度 / 状态 / 反馈组件选型 / 设置页排版 / 动效 / 无障碍规则与检查清单 |
| `skills/app-ui/references/forms.md` | 13 种表单控件选型 + 一句提示词（浮动标签、验证码方格、拖拽上传、日期范围、滑块、自动补全、级联、标签输入、密码框、下拉、校验报错、帮助文字） |
| `skills/app-ui/references/motion-glossary.md` | 16 种常见 UI 动效速查 + 一句提示词（Spotlight、Scroll reveal、Border beam、Magnetic Button、Scrollytelling、3D Tilt、Text Scramble、Shimmer、Parallax、Count up、Hover lift、Typewriter、Stagger、Marquee、Spring、Easing）与避坑 |
| `skills/app-ui/references/candidates-and-licenses.md` | 按场景选库（UI 组件、复古 CSS、图标、插画、字体…）+ 许可速查和避坑 |
| `skills/game-ui/SKILL.md` | 游戏 UI 工作流程 7 步：看项目 → 屏幕栈与 HUD → 定风格 → 选控件 / 素材（夏夏 → 候选库 → 自己写）→ 游戏 UI 硬规则 → 许可 → 验收 |
| `skills/game-ui/references/asset-map.md` | 夏夏库按游戏用途的素材映射 + API 速查 + 按游戏元素选候选库（UI、图标、3D、音频、字体）与许可表 |
| `skills/game-ui/references/hud-and-menus.md` | HUD / 菜单 / 缩放 / 焦点 / 可读性 / 事件驱动 / 引擎速记 / 验收步骤 |
| `skills/game-ui/references/licenses.md` | 游戏向素材许可速查、避坑、署名模板 |
| `skills/find_asset.py` | 在夏夏动效库里按关键词 / 期号 / 是否可交互检索组件的命令行脚本 |
| `install.sh` | 一条命令把两个 skill 软链到全局，并克隆配套素材库 |

> 文档里按场景推荐的「其他候选库」（Magic UI、Cult UI、98.css、Kenney、Ninja Adventure、LPC、game-icons、Sonniss 等）**本仓库没有附带代码或素材**，只在 references 里记了用途和许可速查。要用请去它们的官方仓库 / 官网获取，并自行核对许可，别用来路不明的搬运副本。

## 安装

要求：[Claude Code](https://claude.com/claude-code)、Python 3.8+、git。

```bash
git clone https://github.com/kowems/app-game-ui-skills.git
cd app-game-ui-skills
./install.sh
```

`install.sh` 做两件事：

1. 把 `skills/app-ui`、`skills/game-ui` 软链（快捷方式）到 `~/.claude/skills/`；想装到别处可设环境变量 `CLAUDE_SKILLS_DIR`。
2. 如果仓库根目录还没有 `xiaxia-motion-library/`，自动 `git clone` 夏夏动效库（约 83 MB）。

装完新开一个 Claude Code 会话，技能列表里就会出现 `app-ui` 和 `game-ui`，说“做个 APP 页面”“做个游戏 HUD”时会自动用上。

不想跑脚本也可以手动装：

```bash
git clone --depth 1 https://github.com/xiaxia-motion/xiaxia-motion-library xiaxia-motion-library
mkdir -p ~/.claude/skills
ln -sfn "$PWD/skills/app-ui" ~/.claude/skills/app-ui
ln -sfn "$PWD/skills/game-ui" ~/.claude/skills/game-ui
```

（如果 `~/.claude/skills/app-ui` 或 `game-ui` 已经是同名实体目录，先挪走或删掉。）

## 检索脚本怎么用

```bash
python3 skills/find_asset.py 底部导航            # 关键词搜索（匹配名称、编号、简介、实现方式、期名）
python3 skills/find_asset.py --notes              # 37 期总览（期号、组数、可交互数、标题）
python3 skills/find_asset.py --note 37            # 只看第 37 期
python3 skills/find_asset.py --interactive 加载   # 只看可真实交互的
python3 skills/find_asset.py --json 点赞          # 输出 JSON
python3 skills/find_asset.py --limit 0 导航       # 不截断，显示全部
python3 skills/find_asset.py --lib /path/to/xiaxia-motion-library 导航   # 指定素材库位置
```

素材库位置按这个顺序找：`--lib` 参数 → 环境变量 `XIAXIA_LIB` → 本仓库根目录的 `xiaxia-motion-library/` → 当前目录的 `xiaxia-motion-library/`。**你用 `--lib` 或 `XIAXIA_LIB` 明确指的路径里没有 `catalog.json` 时会直接报错**，不会静默改用别的库。装到全局后也可以用 `python3 ~/.claude/skills/app-ui/../find_asset.py 导航`。

退出码：`0` 有结果、`1` 没找到（`--json` 时输出 `[]`）、`2` 参数有问题（路径不对、期号不存在等），方便脚本判断。

## 可选搭配

下面这些 skill 不是本仓库的一部分；环境里装了的话，workflow 会自动提示配合使用：

- `design-md`：84 套品牌设计规范，用户点名“仿 Apple / Stripe 风”时 `app-ui` 会用它。
- `game-ui-ux`：HUD / 菜单的布局、缩放、安全区、手柄焦点细节（`game-ui` 的默认搭档）。
- `game-feel`：按钮弹性、转场、震动 / 顿帧等手感。
- `auditing-game-screen-readability`、`gating-intent-legibility`、`create-game-assets`、`smoke-testing-web-games`、`web-game-playtest`：画面可读性审查、意图可读性测试、美术素材、网页游戏冒烟 / 试玩。
- `web-design-guidelines`、`impeccable`：`app-ui` 做完后复检界面。

## 许可与免责

- **本仓库的代码与文档：[MIT](LICENSE)**，可商用、可修改、可再发布（保留版权与许可文本）。
- **配套的 xiaxia-motion-library 是另一个仓库，不包含在本仓库内**。它以 MIT 为主，但随包附带的第三方素材各有许可：
  - 第 20 期 6 个包（`20-brut-concrete`、`creative`、`facade`、`peel`、`services`、`triptych`）里的建筑照片是 **CC BY-SA 3.0 / 4.0**：要署名，且衍生作品须按相同方式共享；
  - 第 23、25 期的部分包附带 `Outfit` 字体（SIL OFL 1.1）；
  - 第 24 期 PixelFX（MIT）；旧包里的 React / ReactDOM（MIT）；
  - 不含商用背景配乐（音效为 Web Audio 现场合成）。
- **其他候选库均未随本仓库附带**。references 里的许可信息核对日期为 2026-12-26，许可可能变化，商用前请复核官方页面。拿不准就别用，或先咨询专业律师。
- 本仓库里的排版、无障碍、许可是避坑建议，不构成法律意见。
