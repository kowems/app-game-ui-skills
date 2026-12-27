---
name: game-ui
description: 做游戏界面（HUD、主菜单、暂停/设置/结算/背包/商店、血条、进度条、按钮、加载、摇杆旋钮、计分等）时使用：按游戏界面元素从候选素材库挑美术/控件与风格（像素 UI 包、图标、3D、音效、字体等），按分辨率缩放、安全区、手柄/键盘焦点、可读性、反馈动效规则落地，并核对商用许可。用户说"做游戏 UI/HUD/菜单/界面""血条/按钮/加载动画/暂停页/结算页""像素风/复古风 UI""界面看不清/点不到/不好看"时都应使用。不用于普通 APP 页面（用 app-ui）；装了 game-ui-ux 时配合使用（它管引擎布局/焦点细节，本 skill 管素材选型、风格统一与落地验收）。
license: MIT
metadata:
  display_name: 游戏 UI 界面设计
  display_description: 做游戏 HUD / 菜单 / 结算 / 背包 / 商店界面：按界面元素从开源素材库挑美术、控件和音效，按硬规则落地。
---

# 游戏 UI：按界面元素去开源素材库找现成美术与控件

**素材默认从候选库找。** 第 4 步的「按游戏界面元素选库」表覆盖大多数需求：像素风整套 UI、技能图标、复古系统风、网页动效菜单、像素角色场景、3D 模型贴图、音效、字体；完整名单和许可速查在 [`references/asset-map.md`](references/asset-map.md) 和 [`references/licenses.md`](references/licenses.md)。

- 这些库**没有随本仓库附带素材**：挑中哪个就去它的官方渠道获取，核对包内 `LICENSE` / `SOURCE.md` 再引入，别用来路不明的搬运包。
- **可选补充**：本地若已克隆 [xiaxia-motion-library](https://github.com/xiaxia-motion/xiaxia-motion-library)（夏夏动效库：352 组网页 Canvas 控件 / 动效，MIT），可以用检索脚本搜一两个控件补进来；**没克隆就跳过，不影响流程**。它默认在仓库根目录 `xiaxia-motion-library/`，也可用环境变量 `XIAXIA_LIB` 或脚本的 `--lib` 指到别处。

## 什么时候用

- 做或改游戏 HUD（游戏画面上常驻的信息：血条、分数、计时、小地图等）、菜单、弹窗、结算页、背包、商店、设置页。
- 给游戏挑现成的按钮 / 进度条 / 加载 / 旋钮 / 滑块 / 开关 / 像素或复古风 UI。
- 修"看不清、点不到、手柄选不了、换分辨率就乱、挡住角色"这类游戏界面问题。
- **不用**：普通 APP / 网页页面 → 用 `app-ui`；只想知道引擎控件属性 → 用具体引擎 skill；只想做美术素材 → `create-game-assets`。

## 工作流程（按顺序，别跳）

### 1. 先看清项目

- 引擎与版本（Godot / Unity / Cocos Creator / HTML5 Canvas / Phaser / Pixi 等）、目标分辨率与横竖屏、输入方式（触屏 / 手柄 / 键盘鼠标）、美术风格（像素 / 矢量 / 手绘 / 3D）、已有 UI 代码与字体。
- 已有项目先读现有 UI 场景 / 预制体 / 样式与 HUD 更新方式，别推倒重来。
- 画面方向：确认 UI 是屏幕空间（盖在画面上）还是世界空间（跟着角色 / 场景走），还是"画在游戏世界里"的界面（diegetic，如游戏内看板）；三者别混着做。

### 2. 定屏幕结构与 HUD 布局

- 屏幕用**栈**管理，不要用一堆布尔开关：`title → game（HUD）→ pause → settings → confirm → results`；叠一层就 push，返回就 pop；**只有最上层接收输入**，关掉后焦点还给下层触发它的控件。
- HUD 锚定四角 / 边缘，不写死坐标；统一参考分辨率（常见 1920×1080）和缩放策略（`expand` / letterbox）；血条、计时、提示等关键信息放进安全区（避开刘海、圆角、手柄提示条）；装饰可以出血。
- HUD 由**事件驱动**更新（`health_changed`、`score_changed` 等信号 / 事件），不要每帧轮询；连接时先设一次初始值。
- 暂停时游戏停、菜单不能停：暂停菜单的动画和输入用真实时间（不随 `timeScale = 0` 冻住）。
- 细节做法（含 Godot / Unity / Cocos / 网页 Canvas 速记）见 [`references/hud-and-menus.md`](references/hud-and-menus.md)；如果环境里有 `game-ui-ux` skill，布局 / 焦点 / 缩放按它执行（没装、想要更细的引擎代码：按「搭档 skill」一节装）。

### 3. 定一套和游戏美术一致的视觉风格

**一个游戏只用一个风格家族**，别像素 + 玻璃 + 新拟物混搭。先看游戏本体是什么画风，再对号入座：

| 游戏画风 / 气质 | 先去这些候选库（未随附，自行获取并核许可） | 本地夏夏库可选参考（已克隆才用） |
| :--- | :--- | :--- |
| 像素 / 复古街机 | Kenney UI Pack（CC0）、Ninja Adventure（CC0）、0x72 DungeonTileset II（CC0）、Tiddybub 2D 的 ui 93 包（自称 CC0，抽验 SOURCE.md）、Sunny Land（CC0，配乐另署名） | 24 期像素打斗引擎（含 16-bit 街机 HUD）、26 期 `pixel` 掌机开关、27 期 `lego` 积木进度条、35 期 `pixel` 像素暴击 |
| 复古怀旧（老系统 / 橡皮管 / 机械） | 98.css / XP.css / 7.css / NES.css / system.css（MIT；React95 别用微软图片） | 15 期复古橡皮管 13 组、22 期打字机键盘、31 期辉光管 / 点阵 / 机械腕表时钟、28 期复古分贝针表 |
| 现代 / 玻璃 / 霓虹 / 科技 | Cult UI、Magic UI、Animata、HyperUI（MIT）；React Bits、Animate UI（MIT + Commons Clause） | 32 期浮光 16 种（Web Components）、21 期弥散光 9 种、17 期冰蓝拟物 16 种、34 期旋钮、33 期滑块、29 期按钮 |
| 极简 / 几何 / 新拟物 / 新粗野 | Origin UI、HyperUI、Uiverse Galaxy（MIT） | 16 期几何 15 种、18 期黑白极简 14 种、19 期新拟物 14 种、20 期新粗野 37 组（13 组可操作） |
| 写实 / 3D | Poly Haven、ambientCG、KayKit、Quaternius（CC0 为主）等 3D / 贴图 | 21 期（Three.js 金属与光球参考）、24 期（像素引擎参考） |

- 定颜色、字体、圆角、描边、状态色等 token；和游戏主画面共用同一套色板。
- **分清素材形态**：PNG / 精灵表 / 九宫格 / 矢量（Kenney、Ninja Adventure、LPC 等）能直接导入 Godot / Unity / Cocos；纯 CSS 库和夏夏的网页 Canvas 2D / Web Components 只适合 HTML5 / 网页游戏 / WebView，在引擎里当视觉参考、自己重画成 NinePatch / 精灵 / 主题。别把别人游戏的美术扒进自己的游戏。

### 4. 选控件 / 素材（先按元素查候选库 → 本地夏夏库可选补充 → 自己画）

**① 默认：按游戏界面元素找候选库**（**未随本仓库附带**，挑中后去官方仓库 / 官网获取并核对许可；完整名单和许可见 [`references/asset-map.md`](references/asset-map.md) 第一节、[`references/licenses.md`](references/licenses.md)）：

| 要做的界面元素 / 素材 | 候选库（许可） |
| :--- | :--- |
| 像素风整套 UI（按钮、面板、边框、图标） | Kenney（CC0，UI Pack 430 文件）、Ninja Adventure（CC0）、Tiddybub/2d-assets（自称 CC0，含 ui 93 包，用前抽验 `SOURCE.md`）、0x72 DungeonTileset II（CC0 瓦片） |
| 技能 / 武器 / 装备 / 状态图标 | game-icons/icons（CC BY 3.0，4000+ SVG，要署名）；通用图标（Lucide、Phosphor 等 MIT）见 app-ui |
| 复古系统风（老 PC / 红白机 / 老 Mac） | 98.css、XP.css、7.css、NES.css、system.css（MIT；React95 别用微软 Windows 图片） |
| 网页游戏 / React 的动效菜单、弹窗 | Cult UI、Magic UI、Animata、HyperUI、Uiverse Galaxy（MIT）；React Bits、Animate UI（MIT + Commons Clause，不能单卖组件） |
| 像素角色 / 场景 / 动画 | Kenney、Ninja Adventure、Sunny Land（CC0，配乐另署名）；Tiddybub 2d-assets（自称 CC0）；LPC（CC BY-SA 3.0 + GPLv3，衍生同协议共享） |
| 3D 模型 / 贴图 / HDRI | KayKit、Quaternius（CC0 为主）、Poly Haven、ambientCG、ShareTextures（CC0）；NASA 3D（别用徽标、别暗示背书） |
| 音效 / UI 音 / 短 BGM | Kenney 音频、Sonniss GDC 2026、free-sfx-library、Meta Open Sound（Oculus 包 CC BY 4.0）、SoundKit、homebrew_vgm（CC0）；Incompetech（CC BY 4.0 要署名）；Freesound / OpenGameArt / Mixkit 逐个看 |
| 字体 | Google Fonts、霞鹜文楷 / 得意黑 / 思源（OFL 1.1）、MiSans、阿里巴巴普惠体；像素字体逐个核许可 |

- **按引擎选**：Godot / Unity / Cocos 优先选能直接当精灵、九宫格、图集导入的素材包（Kenney、Ninja Adventure、LPC 等，多为 PNG / Spritesheet / 矢量）；纯 CSS 库（98.css 等）只适合 HTML5 / WebView 游戏或当视觉参考。去官网 / 官方仓库下载并核对包内 `LICENSE` / `SOURCE.md`，**别用来路不明的搬运包**（PixelSRPG-Forge 来源不明别商用；BBC 音效商用要买授权；FreePD 已停站）。

**② 可选补充：本地已克隆夏夏动效库时**（MIT；只覆盖网页 Canvas 控件这一类，**没克隆就跳过这步**）：

- 搜：`python3 scripts/find_asset.py <关键词>`（在本 skill 目录下跑；装到全局后是 `python3 ~/.claude/skills/game-ui/scripts/find_asset.py <关键词>`；支持 `--note 37`、`--notes`、`--interactive`）。游戏用途映射和每个组件 API 见 [`references/asset-map.md`](references/asset-map.md) 第二节。
- **血条 / 经验条 / 蓄力条 / 读条 → 27 期进度条（10 种材质：`liquid`、`fuse`、`magma`、`cyber`…）或 32 期 `ag-progress`**；加载 / 过场 → 30 期；倒计时 / 计时 → 31 期。
- 现成可直接接的：底部导航（37 `XiaxiaNav.*`）、下拉刷新（36 `XiaxiaPull.*`）、点赞 / 连击（35 `XiaxiaLikes.*`）、旋钮 / 档位（34 `XiaxiaKnobs.*`）、滑块（33 `XiaxiaSliders.*`）、加载（30 `drawLoading`）、时钟（31 `drawClock`）、浮光 Web Components（32）；开关（26）、进度条（27）、音量（28）、按钮（29）、键盘（22）、卡片（23）；整套模板在 16~21 期。
- 接入：解压 `xiaxia-motion-library/zips/<id>.zip` → 复制 `effect.js`（需要时加 `sound.js`、`style.css`、`vendor/`）→ **接口分期号**：33~37 期照包内 `README.md` 调 `mount(canvas, 选项)`、卸载 `destroy()`；30/31 期是全局 `drawLoading/drawClock(canvas, position, options)`；32 期是 Web Components；26~29 期整包 iframe 或改 `viewer.js`；16~21 期是播放器包（`window.singleEffect.seek(秒)/play()/pause()`，20 期另有 `NeoEffect.draw`）。保留 `LICENSE.txt` 和 `vendor/` 第三方库许可。
- zip 内部布局：1~28 期文件在根目录，29~37 期在同名子目录（如 `37-nav-bookmark/effect.js`）；整期包 `32-afterglow`、`33-sliders`、`34-knobs`、`35-likes`、`36-pull-refresh`、`37-bottom-nav` 不在 catalog 里，想一次拿全某期用它们。

**③ 都没有合适的自己画 / 自己写**，别硬凑；一屏只放 1 个主风格 + 必要的次要动效。

### 5. 游戏 UI 硬规则（细节在 `references/hud-and-menus.md`）

- **一眼能读**：1080p 下正文 ≥ 18px（PC）/ 26px（主机、电视），可放大到 200% 不丢内容；文字对比度 ≥ 4.5:1，大字号 / 关键图标 ≥ 3:1。
- **不只靠颜色**：受伤 / 危险 / 成功除颜色外用图标、数字、形状或文字；让红绿色弱玩家也看得懂。
- **信息要克制**：战斗中只显示当下要用的信息；常驻 HUD 别挡角色、准星和可操作区；不常用的可折叠 / 自动淡出 / 在设置里能关。
- **能用手柄 / 键盘走完**：任何界面打开时先聚焦一个控件；弹窗把焦点锁在内部；返回键回上一层并还原焦点；鼠标移动后不能变成"没有选中项"。
- **触屏要够大**：可点目标 ≥ 44~48px（按逻辑像素换算）；别把按钮放在刘海 / Home 指示条上。
- **像素风 UI 用整数倍缩放**，避免半像素发虚、抖动；文字用像素字体时也要对齐像素网格。
- **本地化留余量**：按钮和标签别写死宽度，预留约 30% 长度；用字符串表。
- **反馈动效**：按钮按下 / 悬停有即时反馈（缩放、高亮、音效）；界面转场 150~300ms；震动 / 闪屏按 `game-feel` 的强度分级（没装就保持轻微、短促，见「搭档 skill」一节），并给"减弱震动 / 减弱闪烁"开关；不要动画挡住输入。
- **暂停**：暂停菜单自身必须能动、能点（用真实时间）。
- **设置页**：一项一行、名称左控件右，整行可聚焦可点；别给整页再套大卡片；每组加组标题，组间留白 > 组内留白；删除存档 / 重置进度单独放最后一组；顺序填写的表单（命名、注册）用上下排。

### 6. 商用许可（动代码 / 动素材前核一遍）

完整许可表见 [`references/licenses.md`](references/licenses.md)。要点：

**候选库（默认来源，逐个核）**

- **CC0 最省心**：Kenney、Ninja Adventure、0x72、Sonniss 音效、Poly Haven、ambientCG、KayKit 等（Tiddybub 自称 CC0，批量用前抽验 `SOURCE.md`）。
- **CC BY 要署名**：game-icons（3.0）、Meta 的 Oculus Audio Pack、Incompetech；**CC BY-SA 要衍生同协议共享**：LPC 美术、OpenMoji → 闭源游戏慎用。
- **逐个素材看**：Freesound（有 CC BY-NC 不能商用）、OpenGameArt、Mixkit（分 Free / Restricted）、站酷字库、DiceBear 各风格。
- ⚠️ 点名避坑：BBC 音效商用要买授权；FreePD 已停站；PixelSRPG-Forge 来源不明别整包商用；Sunny Land 的配乐要单独署名；React95 的 MIT 不含微软 Windows 图片；GSAP 在付费 / 内购游戏里要商业授权。
- 用了就记进 `THIRD_PARTY_NOTICES.md` / `CREDITS.md`，游戏可在设置页「许可与致谢」露出；包内 `LICENSE` / `SOURCE.md` 原样保留。

**本地夏夏库（可选来源，用了才看）**

- 原创代码 **MIT**，可商用，保留版权和许可文本；**不含商用 BGM**（音效是 Web Audio 现场合成）。
- ⚠️ 第 20 期 6 个包的**建筑照片 CC BY-SA**（`20-brut-concrete`、`creative`、`facade`、`peel`、`services`、`triptych`）要署名且衍生同协议共享 → 闭源游戏尽量别用。照片**内嵌在 `media.js` 的 WebP data URL 里**（不是独立图片文件）：换图改对应键的 base64 值并同步 README 署名；20 期另外 6 个包（`check`、`notice`、`poster`、`signal`、`wall-in`、`wall-out`）是自制 AI 配图，23 期纹理是程序生成，24 期贴图 / 配乐 / 配音是代码生成与离线 AI 音色，都可随原创代码用。
- 包内 `vendor/` 第三方库**各自 MIT，许可文件一起带走**：React / ReactDOM / scheduler（1、3~8、11、14 期）、Three.js r180（2、12、13、14 期，20 期 7 包、21 期 9 包）、anime.js / tween.js / TSL / dancing-notes（14 期部分包）、PixelFX（24 期）；第 23/25 期 `Outfit` 字体 OFL 1.1。在 Godot / Unity 里只重画外观时用不到这些库，但别把它们的代码顺手拷进工程。
- **25 期离线包本身零依赖**（纯 Canvas 2D + Web Audio）：GSAP / Motion / Lenis / Rive / Spline 只在原片里出现；自己照着去装这些库时才要核许可。

拿不准：先别用，或明确告诉用户风险。

### 7. 验收（别只看代码，要看画面）

- **关键画面截图**：标题、战斗中（HUD 全显）、暂停、设置、结算、弹窗各截一张；检查文字重叠 / 截断 / 太淡 / 太小 / 一闪而过 / 多余（有 `auditing-game-screen-readability` 就用它审；没装且想用按「搭档 skill」一节装）。
- **多分辨率扫一遍**：至少 1280×720、1920×1080、2560×1080；竖屏游戏加 1080×2340。看裁切、遮挡、安全区、HUD 是否压住可玩区。
- **焦点走查**：不用鼠标 / 触摸，从标题走到结算：打开、上下左右、返回、重开；确认始终有可见焦点、弹窗焦点不逃逸、关闭后焦点还原。
- **意图可读性**（进阶可选）：用 `gating-intent-legibility` 采样画面，让没看过设计的人说出目标、选项、风险（没装按「搭档 skill」一节装；一般 UI 任务可以跳）。
- **网页游戏**：用 `smoke-testing-web-games` / `web-game-playtest` 跑一遍加载、待机、输入、重开，抓控制台报错（没装按「搭档 skill」一节装；装不上就手动走一遍）。
- 交付时列：用了哪些素材（期号 + 组件 id / 候选来源）、许可与署名、改了哪些文件、已验证的平台 / 分辨率、没做或待确认项。

## 搭档 skill（用到再装）

下面这些不是必须的，本 skill 自带规则能独立跑完。用到哪一项、环境里又没有（技能列表里看不到）时，先按表里的命令装，或者告诉用户装；装完重开会话生效，装不上（如豆包客户端）就跳过，按本 skill 自带规则做。

| 什么时候用到 | skill | 没装时怎么装 |
| :--- | :--- | :--- |
| HUD / 菜单的布局、缩放、安全区、手柄焦点、屏幕栈，细到引擎代码（默认搭档，做游戏界面时值得装） | `game-ui-ux` | `npx skills add gamedev-skills/awesome-gamedev-agent-skills --skill game-ui-ux -g` |
| 按钮弹性、转场、震动 / 顿帧等手感的强度分级（HUD 反馈别盖过玩法） | `game-feel` | `npx skills add gamedev-skills/awesome-gamedev-agent-skills --skill game-feel -g` |
| 验收时审关键画面是否重叠 / 截断 / 太淡 / 太小 / 太短 | `auditing-game-screen-readability` | `npx skills add abagames/agentic-gamedev-skills --skill auditing-game-screen-readability -g` |
| 测没玩过的人能不能从画面读出目标 / 选项 / 风险（进阶可选） | `gating-intent-legibility` | `npx skills add abagames/agentic-gamedev-skills --skill gating-intent-legibility -g` |
| 缺的图标 / 精灵 / 贴图，要制作或采集 | `create-game-assets` | `npx skills add gamedev-skills/awesome-gamedev-agent-skills --skill create-game-assets -g` |
| 网页游戏冒烟：加载、待机、输入、重开，抓控制台报错 | `smoke-testing-web-games` | `npx skills add abagames/agentic-gamedev-skills --skill smoke-testing-web-games -g` |
| 网页游戏真实输入试玩 + 截图 + 状态核对 | `web-game-playtest` | `npx skills add gamedev-skills/awesome-gamedev-agent-skills --skill web-game-playtest -g` |

- 其他配合：`game-docs`（把界面 / 流程写进 GDD）；普通 APP 界面 → `app-ui`。

## 参考文件

- [`references/asset-map.md`](references/asset-map.md)：**默认先看这份**——按游戏界面元素选库表 + 候选游戏素材表（2D / 像素 UI / 3D / 音频 / 图标字体，含许可）；第二节是本地夏夏库的用途映射与 API 速查（可选）。
- [`references/hud-and-menus.md`](references/hud-and-menus.md)：HUD / 菜单 / 缩放 / 焦点 / 可读性 / 事件驱动 / 引擎速记 / 验收步骤。
- [`references/licenses.md`](references/licenses.md)：游戏向素材许可速查、避坑、署名模板。
