# APP UI & 游戏 UI Skills

给 AI 编程助手用的两个界面制作 skill：带着 AI **按场景去开源素材库找现成 UI 控件 / 动效 / 美术**，再按硬规则落地。

- 做 APP / H5 / 小程序 / 后台界面 → **`app-ui`**
- 做游戏 HUD / 菜单 / 暂停 / 结算 / 背包 / 商店界面 → **`game-ui`**

两个 skill 会带着 AI 走完整流程：先看清项目、定一套视觉风格和配色字号 → 挑 1~2 个现成控件 / 动效 / 素材（**按场景 / 游戏元素查候选库 → 本地已有素材可选补充 → 都没有就自己写**）→ 按硬规则落地（触控尺寸、安全区、对比度、状态反馈、手柄焦点、分辨率缩放、可读性）→ 核对商用许可 → 自检与交付。

素材来源是 references 里整理的 **106 个开源候选库**，覆盖动效 / UI 组件、复古系统 CSS、加载动画、图标、表情头像插画、字体、游戏 2D / 像素美术、3D 贴图、音效、索引工具十类，每个都记了用途、许可和避坑；清单末尾另列 1 个可选本地素材库。**完整名单见下面的[候选素材库清单](#候选素材库清单)**。

## 里面有什么

| 路径 | 内容 |
| :--- | :--- |
| `skills/app-ui/SKILL.md` | APP UI 工作流程 6 步：看项目 → 定视觉方向 → 挑控件 / 素材（按场景查候选库 → 可选补充 → 自己写）→ 排版与反馈规则 → 许可 → 自检交付 |
| `skills/app-ui/references/candidates-and-licenses.md` | **选库主表**：按场景 / 技术栈挑库（组件、复古 CSS、图标、插画、字体…）+ 各库许可速查和避坑 |
| `skills/app-ui/references/layout-and-feedback.md` | 触控 / 安全区 / 对比度 / 状态 / 反馈组件选型 / 设置页排版 / 动效 / 无障碍规则与检查清单 |
| `skills/app-ui/references/forms.md` | 13 种表单控件选型 + 一句提示词（浮动标签、验证码方格、拖拽上传、日期范围、滑块、自动补全、级联、标签输入、密码框、下拉、校验报错、帮助文字、必填星号） |
| `skills/app-ui/references/motion-glossary.md` | 16 种常见 UI 动效速查 + 一句提示词（Spotlight、Scroll reveal、Border beam、Magnetic Button、Scrollytelling、3D Tilt、Text Scramble、Shimmer、Parallax、Count up、Hover lift、Typewriter、Stagger、Marquee、Spring、Easing）与避坑 |
| `skills/game-ui/SKILL.md` | 游戏 UI 工作流程 7 步：看项目 → 屏幕栈与 HUD → 定风格 → 选控件 / 素材（按元素查候选库 → 可选补充 → 自己画）→ 游戏 UI 硬规则 → 许可 → 验收 |
| `skills/game-ui/references/asset-map.md` | **选库主表**：按游戏界面元素挑库 + 候选素材表（2D / 像素 UI / 3D / 音频 / 图标字体，含许可） |
| `skills/game-ui/references/hud-and-menus.md` | HUD / 菜单 / 缩放 / 焦点 / 可读性 / 事件驱动 / 引擎速记 / 验收步骤 |
| `skills/game-ui/references/licenses.md` | 游戏向素材许可速查、避坑、署名模板 |
| `skills/app-ui/scripts/find_asset.py`（`game-ui/scripts/` 里有同名副本） | 可选检索脚本：按关键词 / 期号 / 是否可交互查本地素材库（需自备本地素材；Python 3.8+） |
| `install.sh` | 一条命令把两个 skill 软链到目标 skills 目录（默认 `~/.claude/skills`，可用 `--dir` 指定） |
| `pack.sh` | 把两个 skill 打成 zip（`dist/app-ui.zip`、`dist/game-ui.zip`，`SKILL.md` 在压缩包根目录），用于豆包客户端「上传技能」 |
| `.claude-plugin/marketplace.json`、`.claude-plugin/plugin.json` | Claude Code 插件市场 / 插件清单：让 `/plugin marketplace add` 能直接安装两个 skill |

> 文档里推荐的候选库**本仓库没有附带代码或素材**，只在 references 里记了用途和许可速查。要用请去它们的官方仓库 / 官网获取，并自行核对许可，别用来路不明的搬运副本。

## 安装

仓库按标准 skill 格式组织（每个 skill 一个文件夹，里面有 `SKILL.md`、`references/`、`scripts/`），下面四种装法任选一种就行（别重复装，否则技能列表里会有两份）。

### 方式一：skills CLI（一条命令，支持 Claude Code / Codex / Cursor / OpenCode 等几十个工具）

需要 Node.js 22.20 或更高版本。

```bash
npx skills add kowems/app-game-ui-skills                               # 交互式：选 skill、选工具、选装项目里还是全局
npx skills add kowems/app-game-ui-skills --skill '*' -g -a claude-code  # 例：两个 skill 都全局装给 Claude Code
```

`-a` 填工具名（`claude-code`、`codex`、`cursor`、`opencode`…），`-g` 是装到用户级全局目录（不加就是装到当前项目）。装完 `npx skills list` 看已装列表，`npx skills update` 更新。

### 方式二：Claude Code 插件市场

在 Claude Code 会话里输入：

```
/plugin marketplace add kowems/app-game-ui-skills
/plugin install app-game-ui@app-game-ui-skills
```

或用终端命令：`claude plugin marketplace add kowems/app-game-ui-skills`、`claude plugin install app-game-ui@app-game-ui-skills`。插件的两个 skill（`app-ui`、`game-ui`）会出现在技能列表里；之后用 `/plugin` 面板或 `claude plugin update app-game-ui` 更新。

### 方式三：克隆下来跑脚本（或手动放）

要求：git；以及一个支持 `SKILL.md` 技能格式的 AI 编程助手（Claude Code、Codex、WorkBuddy 等都可以）。用检索脚本才需要 Python 3.8+。

```bash
git clone https://github.com/kowems/app-game-ui-skills.git
cd app-game-ui-skills
./install.sh                          # 默认装到 Claude Code 的 ~/.claude/skills/
./install.sh --dir <你的skills目录>     # 用其他工具（Codex、WorkBuddy…）时指向它约定的 skills 目录
```

`install.sh` 把 `skills/app-ui`、`skills/game-ui` 软链（快捷方式）到目标 skills 目录；不传 `--dir` 时，默认是环境变量 `CLAUDE_SKILLS_DIR` → `~/.claude/skills/`。

不想跑脚本也可以手动装（下面以 Claude Code 的 `~/.claude/skills` 为例，换成你的工具约定的 skills 目录即可）：

```bash
mkdir -p ~/.claude/skills
ln -sfn "$PWD/skills/app-ui" ~/.claude/skills/app-ui
ln -sfn "$PWD/skills/game-ui" ~/.claude/skills/game-ui
```

（如果目标目录里 `app-ui` 或 `game-ui` 已经是同名实体目录，先挪走或删掉。）

装完新开一个会话，你的 AI 编程助手技能列表里就会出现 `app-ui` 和 `game-ui`，说“做个 APP 页面”“做个游戏 HUD”时会自动用上。

### 方式四：豆包（豆包工作客户端，手动上传）

豆包工作（电脑客户端「工作任务」模式）的技能格式和这里一致，就是同一套 Agent Skills 标准（文件夹里要有 `SKILL.md`，开头是 YAML 的 `name` 和 `description`）。豆包目前不在 skills CLI 的支持列表里，所以这条要在豆包客户端里手动传：

1. 把仓库克隆下来（或点 GitHub 的 **Code → Download ZIP** 解压），拿到 `skills/app-ui`、`skills/game-ui` 两个文件夹；也可以运行 `./pack.sh`，用它在 `dist/` 里打好的 `app-ui.zip`、`game-ui.zip`。
2. 打开豆包客户端 → 左侧「插件·技能·伙伴」→「技能」→ 右上角「+ 添加」→「上传技能」→ 选 `skills/app-ui` 文件夹（或 `dist/app-ui.zip`）；再传一次 `skills/game-ui`（或 `dist/game-ui.zip`）。
3. 使用时在对话框里输入 `/` 或 `@` 搜 `app-ui` / `game-ui` 来指定技能，不指定时豆包会按需求自动匹配。

### 让 AI 帮你装（复制这段 prompt）

把下面这段直接发给你的 AI 编程助手：

```text
帮我安装 app-game-ui-skills 里的两个界面 skill（app-ui、game-ui）：
1. 按你用的 AI 编程工具选标准方式装（不确定用哪种就先问我）：
   - Claude Code：在会话里运行 /plugin marketplace add kowems/app-game-ui-skills，再 /plugin install app-game-ui@app-game-ui-skills；
   - 其他支持 skills CLI 的工具（Codex、Cursor、OpenCode 等）：运行 npx skills add kowems/app-game-ui-skills --skill '*' -g -a <工具名>；
2. 标准方式用不了时：把 https://github.com/kowems/app-game-ui-skills.git 克隆到任意本地目录，把 skills/app-ui、skills/game-ui 软链到工具约定的全局 skills 目录（可运行 ./install.sh --dir <目标目录>）；
3. 如果你用的是豆包工作客户端（不能放 skills 目录）：把仓库克隆下来运行 ./pack.sh，生成 dist/app-ui.zip、dist/game-ui.zip，然后告诉我文件在哪，我在豆包 插件·技能·伙伴 → 技能 → + 添加 → 上传技能 里分别上传；
4. 确认 app-ui/SKILL.md 和 game-ui/SKILL.md 能读到，然后告诉我装好了。
```

## 候选素材库清单

两个 skill 挑素材就是从下面这些库里挑（`references` 里还有更细的「按场景 / 按界面元素选库」表和接入注意）。**本仓库没有附带它们的代码或素材**：挑中哪个 → 去它的官方仓库 / 官网获取 → 按对应许可引入项目，别用来路不明的搬运副本。

许可核对日期 **2026-12-26**；数量、体积都来自各仓库 / 官网自述，许可会变，商用前请复核官方页面。图例：✅ 可商用且义务轻（保留许可文本即可）；⚠️ 有坑，先看「许可 / 注意」列。

### 1. 动效 / UI 组件

| 库 | 是什么 | 许可 / 注意 |
| :--- | :--- | :--- |
| [Magic UI](https://github.com/magicuidesign/magicui) | React + Tailwind 动效组件，复制粘贴即用，带 MCP / Agent Skill | **MIT** ✅ |
| [Animata](https://github.com/codse/animata) | 167 个 React 动效组件（文本、卡片、按钮、背景） | **MIT** ✅ |
| [Cult UI](https://github.com/nolly-studio/cult-ui) | 150+ 个 shadcn/ui 动效组件 | **MIT** ✅ |
| [Origin UI](https://github.com/origin-space/originui) | Cal.com 官方设计系统 / 复制粘贴组件库 | **MIT** ✅ |
| [HyperUI](https://github.com/markmead/hyperui) | 免费 Tailwind 组件（营销页、后台、电商） | **MIT** ✅ |
| [Uiverse Galaxy](https://github.com/uiverse-io/galaxy) | 3000+ 个 HTML / CSS / Tailwind 小控件（按钮、开关、加载…） | **MIT** ✅（社区作品，署名不强制） |
| [React Bits](https://github.com/DavidHDev/react-bits) | 220+ 个 React 动画组件 / 背景 | **MIT + Commons Clause**：能放进产品商用，不能单卖 / 再分发组件本身 |
| [Animate UI](https://github.com/imskyleen/animate-ui) | 给 shadcn/ui 组件加动画的发行版 | **MIT + Commons Clause**，同上 |
| [LeiBox](https://github.com/leishifu666/LeiBox) | 中文网页交互与动效库：在线试玩、按框架取源码（React / Vue / Svelte / Solid / Preact / 原生 JS），带 AI Skill | **MIT + Commons Clause**；部分组件复现公开设计，逐组件看来源 |
| [Float UI](https://github.com/MarsX-dev/floatui) | React / Tailwind 组件与网站模板 | **自定义许可**：可做无限产品、可卖终端产品；不能单独分发组件，也不能做成"让用户自己搭产品"的组件器 |
| [Motion](https://github.com/motiondivision/motion)（原 Framer Motion） | 主流 JS / React / Vue 动画库 | **MIT** ✅ |
| [AutoAnimate](https://github.com/formkit/auto-animate) | 一行代码给列表增删 / 移动加过渡 | **MIT** ✅ |
| [MotionShelf](https://github.com/haozi-techhub/motionshelf) | 43 个网页动效案例 + 提示词 + 索引，可离线打开 | 首页没写许可，**用前先核仓库 LICENSE** |
| [frontend-interaction-lab](https://github.com/kuntechnology/frontend-interaction-lab) | 61 个前端交互 demo + 可复制提示词 | 许可待核，只当参考 |
| [js-effects](https://github.com/sunyctf/js-effects) | 前端 JS 特效合集（jQuery 时代风格居多） | 没看到明确许可，**只当参考别直接搬** |
| ⚠️ [Animate.css](https://github.com/animate-css/animate.css) | 最有名的 CSS 动画集合 | **已不是 MIT**：现行 Hippocratic License 2.1（带使用限制），商业项目不想折腾就别用 |
| ⚠️ [Hover.css](https://github.com/IanLunn/Hover) | CSS 悬停动效集合 | 个人 / 开源免费，**商用要买商业授权** |
| ⚠️ [GSAP](https://github.com/greensock/GSAP) | 老牌动画库（官方称 100% 免费） | "No Charge" 免费许可有前提：**终端用户不能为产品付任何费用**；付费 APP / 内购游戏要买 Business 授权（客户一次性付你开发费没问题） |

### 2. 复古系统 UI CSS（怀旧风 APP / 游戏菜单很顺手）

| 库 | 复刻的样子 | 许可 / 注意 |
| :--- | :--- | :--- |
| [98.css](https://github.com/jdan/98.css) | Windows 98 | **MIT** ✅ |
| [XP.css](https://github.com/botoxparty/XP.css) | Windows XP | **MIT** ✅ |
| [7.css](https://github.com/khang-nd/7.css) | Windows 7 | **MIT** ✅ |
| [NES.css](https://github.com/nostalgic-css/NES.css) | 红白机像素风 | **MIT** ✅ |
| [system.css](https://github.com/sakofchit/system.css) | 老 Mac | **MIT** ✅ |
| [React95](https://github.com/React95/React95) | Windows 95（React 组件） | **MIT**，但 LICENSE 写明 **Windows 图片版权归微软、不随 MIT 授权** → 别用它的系统图标 / 位图 |

### 3. 加载动画 / CSS 特效 / Lottie

| 库 | 是什么 | 许可 / 注意 |
| :--- | :--- | :--- |
| [SpinKit](https://github.com/tobiasahlin/SpinKit) | 纯 CSS 加载旋转器 | **MIT** ✅ |
| [Loaders.css](https://github.com/ConnorAtherton/loaders.css) | 纯 CSS 加载动画合集 | **MIT** ✅ |
| [css-loaders](https://github.com/lukehaas/css-loaders) | 单元素 CSS 加载动画 | **MIT** ✅ |
| [Epic Spinners](https://github.com/epicmaxco/epic-spinners) | Vue / 通用加载动画合集 | **MIT** ✅ |
| [Magic](https://github.com/miniMAC/magic) | CSS 特效动画集合 | **MIT** ✅ |
| [LottieFiles](https://lottiefiles.com/) | 免费 Lottie 动画（JSON，APP / 网页都能播），播放器 lottie-web 开源 | **每个动画的许可看作者设置** |

### 4. 图标

| 库 | 是什么 | 许可 / 注意 |
| :--- | :--- | :--- |
| [Lucide](https://github.com/lucide-icons/lucide) | 流行开源图标集（shadcn 生态默认） | **ISC** ✅ |
| [Phosphor Icons](https://github.com/phosphor-icons/core) | 多粗细风格的现代图标 | **MIT** ✅ |
| [Heroicons](https://github.com/tailwindlabs/heroicons) | Tailwind 官方图标 | **MIT** ✅ |
| [Bootstrap Icons](https://github.com/twbs/icons) | Bootstrap 官方图标 | **MIT** ✅ |
| [Iconoir](https://github.com/iconoir-icons/iconoir) | 简洁线性图标 | **MIT** ✅ |
| [Tabler Icons](https://github.com/tabler/tabler-icons) | 5000+ 线性图标 | **MIT** ✅ |
| [Material Design Icons](https://github.com/google/material-design-icons) | 谷歌 Material 图标全套 | **Apache 2.0** ✅（保留许可 / NOTICE） |
| [Simple Icons](https://github.com/simple-icons/simple-icons) | 3400+ 品牌 logo SVG | **CC0**；⚠️ 商标本身仍受各品牌规范约束，别暗示合作 |
| [Font Awesome Free](https://github.com/FortAwesome/Font-Awesome) | 老牌图标库免费版 | 图标 **CC BY 4.0（要署名）** / 字体 OFL 1.1 / 代码 MIT |
| [Remix Icon](https://github.com/Remix-Design/RemixIcon) | 中性风图标系统 | 自定义「Remix Icon License v1.0」：可商用 / 可改 / 可随产品分发、署名可选；**不能单独卖图标包** |
| [Iconify icon-sets](https://github.com/iconify/icon-sets) | 200+ 个开源图标集统一成 JSON | **各图标集许可不同**，部分要署名，逐个看 |

> 游戏技能 / 武器 / 装备图标见下面第 7 类的 [game-icons](https://github.com/game-icons/icons)（CC BY 3.0，要署名）。

### 5. 表情 / 头像 / 插画 / 照片

| 库 | 是什么 | 许可 / 注意 |
| :--- | :--- | :--- |
| [Fluent Emoji](https://github.com/microsoft/fluentui-emoji) | 微软官方 emoji（3D / 彩色 / 扁平多套） | **MIT** ✅ |
| [Noto Emoji](https://github.com/googlefonts/noto-emoji) | Google 开源 emoji | 字体 **OFL 1.1**；工具和多数图片 **Apache 2.0** ✅ |
| [Twemoji](https://github.com/jdecked/twemoji) | 原 Twitter emoji（现社区维护） | 图形 **CC BY 4.0（要署名）** / 代码 MIT |
| [OpenMoji](https://github.com/hfg-gmuend/openmoji) | 开源线条 emoji | **CC BY-SA 4.0**：要署名 + 衍生同协议共享（闭源产品慎用） |
| [DiceBear](https://github.com/dicebear/dicebear) | 69 种风格头像，用用户名字符串直接生成 SVG | 代码 MIT；**每个风格许可不同**（CC0 / CC BY 4.0 等），用前看对应风格 |
| [Boring Avatars](https://github.com/boringdesigners/boring-avatars) | 字符串生成 SVG 头像的 React 组件 | **MIT** ✅ |
| [unDraw](https://undraw.co/) | 扁平矢量插画（可改色），空状态常用 | 免费商用、免署名；**禁止** AI 训练、复刻 unDraw、打包转卖 / 再分发插画 |
| [Open Doodles](https://www.opendoodles.com/) | 手绘涂鸦插画 | **CC0** ✅ |
| [Open Peeps](https://www.openpeeps.com/) | 手绘人物插画（可拼装） | **CC0** ✅ |
| [Humaaans](https://www.humaaans.com/) | 可拼装人物插画库 | **CC0** ✅ |
| [Pexels](https://www.pexels.com/license/) | 免费照片 | 可商用、不强制署名；不能原样转卖、不能拼同类图库；不得丑化可识别人物 |
| [Unsplash](https://unsplash.com/license) | 免费照片 | 可商用、不强制署名；不能原样转卖、不能拼同类图库 |

### 6. 字体

| 库 | 是什么 | 许可 / 注意 |
| :--- | :--- | :--- |
| [Google Fonts](https://github.com/google/fonts) | 1000+ 开源字体（含思源、Noto 等中文） | 每个字体目录自带许可，多为 **OFL / Apache** ✅ |
| [Fontsource](https://github.com/fontsource/fontsource) | 把开源字体打包成 npm 自托管 | 工具 **MIT**；字体仍按各自许可 |
| [霞鹜文楷](https://github.com/lxgw/LxgwWenKai) | 中文楷体 | **OFL 1.1** ✅ |
| [得意黑 Smiley Sans](https://github.com/atelier-anchor/smiley-sans) | 中文标题黑体 | **OFL 1.1** ✅ |
| [思源黑体 / 宋体](https://github.com/adobe-fonts/source-han-sans) | Adobe 中文大字库 | **OFL 1.1** ✅ |
| [MiSans（小米）](https://hyperos.mi.com/font/zh/) | 小米字体 | 官网写明「全球免费商用字体」✅（上线前再看当前条款） |
| [阿里巴巴普惠体](https://fonts.alibabagroup.com/) | 阿里字体 | 官网称「永久免费正版商用字体」（保留官方声明） |
| [站酷字库](https://www.zcool.com.cn/special/zcoolfonts/) | 站酷系列字体 | 有免费商用专区，但**每个字体授权范围不同**，逐个看 |
| [wordshub/free-font](https://github.com/wordshub/free-font) | 中文免费商用字体合集（约 1.1 GB） | README 称每款都附授权出处；**使用前仍逐个核原字体授权**，建议只挑需要的字体文件 |
| [dengcao/free-fonts](https://github.com/dengcao/free-fonts) | 1300+ 款可免费商用字体（中文 348 + 英文 980） | 同上；里面有汉仪等仅限特定平台的，逐个核 |

### 7. 游戏 2D / 像素 / UI 素材

| 库 | 是什么 | 许可 / 注意 |
| :--- | :--- | :--- |
| [Kenney](https://kenney.nl/assets) | 2D / 3D / UI / 音频 / 贴图 / 像素，4 万+ 素材（UI Pack 430 文件） | **CC0** ✅ 金标准，游戏 UI 首选 |
| [Tiddybub/2d-assets](https://github.com/Tiddybub/2d-assets) | 1102 个 2D 素材包按类型分好（ui 93、fantasy 249、sci-fi 529…），每包附 `SOURCE.md` | 自称全部 **CC0**；批量用前抽验几包 `SOURCE.md` |
| [Ninja Adventure Asset Pack](https://pixel-boy.itch.io/ninja-adventure-asset-pack) | 像素忍者 RPG：角色、场景、UI、音效 | **CC0** ✅（免署名） |
| [16x16 DungeonTileset II](https://0x72.itch.io/dungeontileset-ii) | 16×16 地牢瓦片 + 角色 | **CC0** ✅ |
| [Sunny Land（ansimuz）](https://opengameart.org/content/sunny-land-2d-pixel-art-pack) | 像素平台跳跃素材 | OpenGameArt 页面标 **CC0**；⚠️ 包内配乐要署名 Pascal Belisle；作者 itch 页只写 Free，认准 OpenGameArt |
| [Liberated Pixel Cup（LPC）](https://lpc.opengameart.org/) | 老牌开源像素素材库 + [网页角色拼装器](https://github.com/sanderfrenken/Universal-LPC-Spritesheet-Character-Generator) | 美术 **CC BY-SA 3.0 + GPLv3 双许可**：要署名 + 衍生同协议共享；拼装器代码 GPL-3.0 → 闭源游戏慎用 |
| [game-icons/icons](https://github.com/game-icons/icons) | 4000+ 游戏 SVG 图标（技能、武器、装备、状态） | **CC BY 3.0**：可商用，**要署名** |
| [awesome-pixel-art](https://github.com/Siilwyn/awesome-pixel-art) | 像素画工具 / 素材 / 教程导航 | 列表 **CC0** ✅ |
| [spritecook-free-game-assets](https://github.com/SpriteCook/spritecook-free-game-assets) | 免费游戏素材（原型 / game jam） | **CC0** ✅ |
| [Papyszoo/CC0-Public-Domain-Sprites](https://github.com/Papyszoo/CC0-Public-Domain-Sprites) | CC0 精灵 / 瓦片 / UI 合集（多为 Kenney） | **CC0**；主要导流自家商店，价值一般 |
| [Pixel Frog](https://pixelfrog-assets.itch.io/) | 像素角色 / 场景（Tiny Swords 等） | 免费 / 付费混合，看各包条款 |
| [OpenGameArt](https://opengameart.org/) | 老牌社区素材站：精灵、瓦片、音效、音乐 | **每个素材许可不同**（CC0 / CC BY / CC BY-SA / GPL / NC），逐个看 |
| ⚠️ [Huu-Yuu/PixelSRPG-Forge](https://github.com/Huu-Yuu/PixelSRPG-Forge) | 像素 SRPG 角色、建筑、地形、特效、图标、音效、UI | 自报 MIT，但含 3 万多张**来源不明**素材 → 商用前逐张核实，别整包用 |

### 8. 3D / 贴图 / 公共领域艺术

| 库 | 是什么 | 许可 / 注意 |
| :--- | :--- | :--- |
| [Quaternius](https://quaternius.com/) | 低模 3D 角色 / 怪物 / 城市 / 动画库 | 以 **CC0** 为主，看具体包页 |
| [Poly Haven](https://polyhaven.com/) | HDRI 环境光、PBR 贴图、3D 模型 | **CC0** ✅ |
| [ambientCG](https://ambientcg.com/) | 1500+ PBR 材质、HDRI、模型 | **CC0** ✅ |
| [KayKit](https://kaylousberg.itch.io/) | 低模角色、地牢、森林、平台跳跃包 | 页面写明 **CC0** ✅；别原样转卖 |
| [ShareTextures](https://www.sharetextures.com/) | CC0 PBR 贴图 + 模型 | **CC0** ✅ |
| [Kimbatt/cc0-textures](https://github.com/Kimbatt/cc0-textures) | CC0 PBR 贴图合集的种子下载 | 打包的是 CC0 贴图；仓库本身只是种子链接 |
| [M3-org/base-meshes](https://github.com/M3-org/base-meshes) | 灰盒 / 基础人体网格 | **CC0** ✅ |
| [Smithsonian Open Access](https://www.si.edu/openaccess) | 史密森尼博物馆开放藏品（含 3D、图片） | **CC0** ✅（[仓库](https://github.com/Smithsonian/OpenAccess) LICENSE 为 CC0-1.0） |
| [The Met Open Access](https://www.metmuseum.org/about-the-met/policies-and-documents/open-access) | 大都会博物馆开放藏品图片与数据 | **CC0** ✅ |
| [NASA 3D Resources](https://science.nasa.gov/3d-resources/) | NASA 3D 模型、贴图 | 模型 / 贴图一般不受美国版权保护；⚠️ **NASA 徽标受保护**，按 NASA 媒体规范，别暗示背书 |
| [Blender Studio](https://studio.blender.org/) | Blender 开源电影的工程资产（订阅下载） | 新片《Charge》资产 **CC0 1.0**；其他片逐片看许可 |

### 9. 音频

| 库 | 是什么 | 许可 / 注意 |
| :--- | :--- | :--- |
| [Sonniss GDC 2026 Game Audio Bundle](https://gdc.sonniss.com/) | 7.47 GB+ 高质量音效（分 zip 下载） | 官方写明**免署名、可商用、不限项目数、终身可用**（下载前读一眼 License Agreement）；注意磁盘 |
| [free-sfx-library](https://github.com/Robj1925/free-sfx-library) | 7863 个音效、约 2.07 GB，13 个来源逐个核过，[在线可听](https://robj1925.github.io/free-sfx-library/) | 全部 **CC0 / 公有领域 / Unlicense** ✅ 免署名 |
| [Meta Open Sound](https://github.com/facebookincubator/Meta-open-sound) | 钢琴 / 吉他 / 贝斯多采样 + 289 个游戏 / VR 音效 | 乐器 **CC0**；⚠️ **Oculus Audio Pack 是 CC BY 4.0（要署名）** |
| [SoundKit](https://github.com/soundza/soundkit) | 250 个音效 + 音乐底床（面向 Remotion / React，带卡点标记） | 音频 **CC0**；代码 MIT ✅ |
| [homebrew_vgm](https://github.com/Beatscribe/homebrew_vgm) | 复古游戏短乐句 / 号角音 | **CC0** ✅（署名可选） |
| [Incompetech](https://incompetech.com/music/royalty-free/music.html) | Kevin MacLeod 的大批 BGM | **CC BY 4.0**：按页面给的格式署名 |
| [Freesound](https://freesound.org/) | 社区音效库 | **每个声音许可不同**（CC0 / CC BY / CC BY-NC），逐个看；NC 不能商用 |
| [Mixkit](https://mixkit.co/license/) | 免费音效 / BGM / 视频 / 插画 | **按素材类型分 Free / Restricted License**，下载前看清是哪种 |
| ⚠️ [BBC Sound Effects](https://sound-effects.bbcrewind.co.uk/) | BBC 音效库 | 个人 / 教育项目免费；**商用要另买授权** |
| ⚠️ [FreePD](https://www.freepd.com/) | 原公有领域音乐站 | **2025 年已永久停站**，别照旧教程去下 |

> 另外 [Kenney 音频包](https://kenney.nl/assets?q=audio)（CC0）和 [OpenGameArt 音频](https://opengameart.org/)（逐素材看许可）也属这一类，见第 7 类。

### 10. 索引 / 工具（告诉你去哪找，不是素材本身）

| 库 | 是什么 | 许可 |
| :--- | :--- | :--- |
| [gresource](https://github.com/wanzaixiaoxin/gresource) | 中文免费游戏素材索引（图片 / 精灵 / 3D / 贴图 / 音频 / 字体 / UI / AI 工具），带结构化 JSON 和[按许可筛选的网页](https://wanzaixiaoxin.github.io/gresource/) | **CC0-1.0** |
| [jammyfu/awesome-game-assets](https://github.com/jammyfu/awesome-game-assets) | 570 个资源、15 大类、5 种语言，每项标许可；另有 `WARNING.md` 列疑似盗版仓库 | 索引本身；各条目许可单独标 |
| [Calinou/awesome-gamedev](https://github.com/Calinou/awesome-gamedev) | 经典自由 / 开源游戏开发资源大全（含反例 Wall of Shame） | 列表 **CC BY-SA 4.0** |
| [madjin/awesome-cc0](https://github.com/madjin/awesome-cc0) | 专收 CC0 素材的清单（3D、贴图、头像、音频） | 列表本身；素材逐个看 |
| [skywind3000/awesome-gamedev](https://github.com/skywind3000/awesome-gamedev) | 游戏开发资源中英文大列表 | 同上 |
| [jobbole/awesome-design-cn](https://github.com/jobbole/awesome-design-cn) | 设计师资源中文导航（图标、配色、素材站） | 同上 |
| [devanshutak25/3d-resources](https://github.com/devanshutak25/3d-resources) | 3D / VFX / 游戏开发资源 hub（自述 4800+ 项、12 大类） | **CC0-1.0** |
| [GameDev-Toolkit/awesome-GameDev-tool](https://github.com/GameDev-Toolkit/awesome-GameDev-tool) | 1000+ 游戏开发工具、24 大类导航 | **CC0-1.0** |
| [Rare-Works/game-assets](https://github.com/Rare-Works/game-assets) | MCP 服务器：让 AI agent 帮你找免费游戏美术并核对署名与许可 | 工具 **MIT** |

### 11. 可选：本地素材库

| 库 | 是什么 | 许可 / 注意 |
| :--- | :--- | :--- |
| [xiaxia-motion-library](https://github.com/xiaxia-motion/xiaxia-motion-library) | 352 组网页 Canvas 控件 / 动效（底部导航、下拉刷新、点赞、滑块、旋钮、加载…）的作品集式素材库；**本仓库不附带**，需要时自行克隆到本地，skill 会把它当可选补充；控件速查与接入说明在 references 里 | 原创代码 **MIT**（保留 `LICENSE.txt`）；第 20 期 6 个包的建筑照片是 **CC BY-SA**（闭源产品要换图）；细节见 references 的许可表 |

## 可选搭配（用到时才装）

下面这些 skill 不是本仓库的一部分，也不是必须的——两个 skill 自带规则就能独立跑完。**用到哪一项、环境里又没有时，skill 里写明了对应安装命令**（也可以照下表直接装；装完重开会话生效）：

| skill | 什么时候用 | 怎么装 |
| :--- | :--- | :--- |
| `design-md` | 用户点名“仿 Apple / Stripe / Notion 风”时 `app-ui` 用它查 84 套品牌设计规范 | 没有公开安装包；直接取 [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) 里对应品牌的 `DESIGN.md` |
| `game-ui-ux` | `game-ui` 的默认搭档：HUD / 菜单的布局、缩放、安全区、手柄焦点，细到引擎代码 | `npx skills add gamedev-skills/awesome-gamedev-agent-skills --skill game-ui-ux -g` |
| `game-feel` | 按钮弹性、转场、震动 / 顿帧等手感的强度分级 | `npx skills add gamedev-skills/awesome-gamedev-agent-skills --skill game-feel -g` |
| `auditing-game-screen-readability` | 验收时审关键画面是否重叠 / 截断 / 太淡 / 太小 / 太短 | `npx skills add abagames/agentic-gamedev-skills --skill auditing-game-screen-readability -g` |
| `gating-intent-legibility` | 测没玩过的人能不能从画面读出目标 / 选项 / 风险（进阶可选） | `npx skills add abagames/agentic-gamedev-skills --skill gating-intent-legibility -g` |
| `create-game-assets` | 缺的图标 / 精灵 / 贴图，要制作或采集 | `npx skills add gamedev-skills/awesome-gamedev-agent-skills --skill create-game-assets -g` |
| `smoke-testing-web-games` | 网页游戏冒烟：加载、待机、输入、重开，抓控制台报错 | `npx skills add abagames/agentic-gamedev-skills --skill smoke-testing-web-games -g` |
| `web-game-playtest` | 网页游戏真实输入试玩 + 截图 + 状态核对 | `npx skills add gamedev-skills/awesome-gamedev-agent-skills --skill web-game-playtest -g` |
| `web-design-guidelines` | `app-ui` 做完后按 Web 界面规范复检 | `npx skills add vercel-labs/agent-skills --skill web-design-guidelines -g` |
| `impeccable` | `app-ui` 做完后深度审设计 / 精修 | `npx impeccable install` |

> 这些 `npx skills add` 命令里的 `-g` 是装到用户级全局目录；用 Claude Code 想直接指定工具时，可再加 `-a claude-code`。

## 许可与免责

- **本仓库的代码与文档：[MIT](LICENSE)**，可商用、可修改、可再发布（保留版权与许可文本）。
- **所有第三方素材库均未随本仓库附带**。references 里的许可信息核对日期为 2026-12-26，许可可能变化，商用前请复核官方页面。拿不准就别用，或先咨询专业律师。
- 几个高频坑：MIT + Commons Clause 不能单卖组件；CC BY 要署名、CC BY-SA 要衍生同协议共享（闭源产品慎用）；Animate.css 已不是 MIT；Hover.css / BBC 音效商用要买授权；GSAP 在付费或内购产品里要商业授权。
- 本仓库里的排版、无障碍、许可是避坑建议，不构成法律意见。
