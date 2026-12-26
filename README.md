# APP UI & 游戏 UI Skills

给 Claude Code（以及其他支持 `SKILL.md` 的 AI 编程助手）用的两个界面制作 skill：带着 AI **按场景去开源素材库找现成 UI 控件 / 动效 / 美术**，再按硬规则落地。

- 做 APP / H5 / 小程序 / 后台界面 → **`app-ui`**
- 做游戏 HUD / 菜单 / 暂停 / 结算 / 背包 / 商店界面 → **`game-ui`**

两个 skill 会带着 AI 走完整流程：先看清项目、定一套视觉风格和配色字号 → 挑 1~2 个现成控件 / 动效 / 素材（**按场景 / 游戏元素查候选库 → 本地已有素材可选补充 → 都没有就自己写**）→ 按硬规则落地（触控尺寸、安全区、对比度、状态反馈、手柄焦点、分辨率缩放、可读性）→ 核对商用许可 → 自检与交付。

素材来源是 references 里整理的 **80+ 个开源候选库**：UI 组件（Magic UI、Cult UI、Animata、Origin UI、HyperUI、Uiverse Galaxy）、复古系统 CSS（98.css、XP.css、NES.css）、图标（Lucide、Phosphor、game-icons）、插画头像（unDraw、Open Peeps、DiceBear）、游戏美术（Kenney、Ninja Adventure、LPC、KayKit）、音效（Sonniss、Kenney、free-sfx-library）、字体（Google Fonts、霞鹜文楷、思源）等，每个都记了用途、许可和避坑。

## 里面有什么

| 路径 | 内容 |
| :--- | :--- |
| `skills/app-ui/SKILL.md` | APP UI 工作流程 6 步：看项目 → 定视觉方向 → 挑控件 / 素材（按场景查候选库 → 可选补充 → 自己写）→ 排版与反馈规则 → 许可 → 自检交付 |
| `skills/app-ui/references/candidates-and-licenses.md` | **选库主表**：按场景 / 技术栈挑库（组件、复古 CSS、图标、插画、字体…）+ 各库许可速查和避坑 |
| `skills/app-ui/references/layout-and-feedback.md` | 触控 / 安全区 / 对比度 / 状态 / 反馈组件选型 / 设置页排版 / 动效 / 无障碍规则与检查清单 |
| `skills/app-ui/references/forms.md` | 13 种表单控件选型 + 一句提示词（浮动标签、验证码方格、拖拽上传、日期范围、滑块、自动补全、级联、标签输入、密码框、下拉、校验报错、帮助文字） |
| `skills/app-ui/references/motion-glossary.md` | 16 种常见 UI 动效速查 + 一句提示词（Spotlight、Scroll reveal、Border beam、Magnetic Button、Scrollytelling、3D Tilt、Text Scramble、Shimmer、Parallax、Count up、Hover lift、Typewriter、Stagger、Marquee、Spring、Easing）与避坑 |
| `skills/app-ui/references/xiaxia-controls.md` | 可选：本地夏夏动效库的控件总表、API 速查、每期款名、接入模板 |
| `skills/game-ui/SKILL.md` | 游戏 UI 工作流程 7 步：看项目 → 屏幕栈与 HUD → 定风格 → 选控件 / 素材（按元素查候选库 → 可选补充 → 自己画）→ 游戏 UI 硬规则 → 许可 → 验收 |
| `skills/game-ui/references/asset-map.md` | **选库主表**：按游戏界面元素挑库 + 候选素材表（2D / 像素 UI / 3D / 音频 / 图标字体，含许可）；附本地夏夏库的用途映射与 API 速查 |
| `skills/game-ui/references/hud-and-menus.md` | HUD / 菜单 / 缩放 / 焦点 / 可读性 / 事件驱动 / 引擎速记 / 验收步骤 |
| `skills/game-ui/references/licenses.md` | 游戏向素材许可速查、避坑、署名模板 |
| `skills/find_asset.py` | 可选：在本地夏夏动效库里按关键词 / 期号 / 是否可交互检索组件 |
| `install.sh` | 一条命令把两个 skill 软链到全局（加 `--with-xiaxia` 才额外拉素材库） |

> 文档里推荐的候选库**本仓库没有附带代码或素材**，只在 references 里记了用途和许可速查。要用请去它们的官方仓库 / 官网获取，并自行核对许可，别用来路不明的搬运副本。

## 安装

要求：[Claude Code](https://claude.com/claude-code)、git；用检索脚本才需要 Python 3.8+。

```bash
git clone https://github.com/kowems/app-game-ui-skills.git
cd app-game-ui-skills
./install.sh
```

`install.sh` 把 `skills/app-ui`、`skills/game-ui` 软链（快捷方式）到 `~/.claude/skills/`；想装到别处可设环境变量 `CLAUDE_SKILLS_DIR`。装完新开一个 Claude Code 会话，技能列表里就会出现 `app-ui` 和 `game-ui`，说“做个 APP 页面”“做个游戏 HUD”时会自动用上。

不想跑脚本也可以手动装：

```bash
mkdir -p ~/.claude/skills
ln -sfn "$PWD/skills/app-ui" ~/.claude/skills/app-ui
ln -sfn "$PWD/skills/game-ui" ~/.claude/skills/game-ui
```

（如果 `~/.claude/skills/app-ui` 或 `game-ui` 已经是同名实体目录，先挪走或删掉。）

## 可选：再拉一份本地动效素材库

skill 默认让 AI 去候选库找素材，**不依赖任何本地素材库**。如果你还想要一份能离线翻、能直接拷进网页项目的 Canvas 控件库，可以额外拉 [xiaxia-motion-library](https://github.com/xiaxia-motion/xiaxia-motion-library)（352 组网页动效 / UI 控件，MIT，约 83 MB）：

```bash
./install.sh --with-xiaxia          # 装 skill 并克隆到仓库根目录
# 或自己克隆到任意位置，再用环境变量指过去
export XIAXIA_LIB=/path/to/xiaxia-motion-library
```

拉了之后，两个 skill 会在选素材时多一条可选补充路径，并可用下面的脚本检索。

### 检索脚本怎么用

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
- **所有第三方素材库均未随本仓库附带**。references 里的许可信息核对日期为 2026-12-26，许可可能变化，商用前请复核官方页面。拿不准就别用，或先咨询专业律师。
- 几个高频坑：MIT + Commons Clause 不能单卖组件；CC BY 要署名、CC BY-SA 要衍生同协议共享（闭源产品慎用）；Animate.css 已不是 MIT；Hover.css / BBC 音效商用要买授权；GSAP 在付费或内购产品里要商业授权。可选拉取的夏夏库以 MIT 为主，但第 20 期 6 个包的建筑照片是 CC BY-SA，闭源产品要换图——细节见 references 的许可表。
- 本仓库里的排版、无障碍、许可是避坑建议，不构成法律意见。
