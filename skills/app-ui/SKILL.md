---
name: app-ui
description: 做或改版 APP 界面（手机 App、H5/网页应用、小程序、后台页面）时使用：按场景从候选素材库挑视觉风格和现成 UI 控件/动效（组件库、复古 CSS、图标、插画、字体等），按触控尺寸、安全区、对比度、状态与反馈落地，并核对素材商用许可。用户说"做 APP 界面/页面/组件""设计 App/H5""仿 XX 品牌风格""加底部导航、下拉刷新、点赞、开关、进度条、加载动画、设置页、悬停子菜单""做表单/注册登录页/输入框/验证码/文件上传/日期选择""加动效/动画（聚光灯、滚动显现、数字递增、打字机）""界面不好看/不好用/重新设计"时都应使用。不用于游戏界面（用 game-ui）。
license: MIT
metadata:
  display_name: APP UI 界面设计
  display_description: 做或改版 APP / H5 / 小程序 / 后台界面：按场景从开源素材库挑控件、动效和风格，按硬规则落地。
---

# APP UI：按场景去开源素材库找现成 UI

**素材默认从候选库找。** 第 3 步的「按场景选库」表覆盖大多数需求：原生 CSS 小控件与加载动画、React + Tailwind 组件、复古系统风、图标、插画 / 头像、字体；完整名单和许可速查在 [`references/candidates-and-licenses.md`](references/candidates-and-licenses.md)。

- 这些库**没有随本仓库附带代码或素材**：挑中哪个就去它的官方仓库 / 官网获取，按各自 README 接入并核对许可，别用来路不明的搬运副本。
- **可选补充**：本地若已克隆 [xiaxia-motion-library](https://github.com/xiaxia-motion/xiaxia-motion-library)（夏夏动效库：352 组网页 Canvas 控件 / 动效，MIT），可以用检索脚本搜一两个控件补进来；**没克隆就跳过，不影响流程**。它默认在仓库根目录 `xiaxia-motion-library/`，也可用环境变量 `XIAXIA_LIB` 或脚本的 `--lib` 指到别处。

## 什么时候用

- 从零做 APP 界面，或给现有项目加页面 / 组件 / 交互 / 改版。
- 用户点名某个品牌或产品的设计风格。
- 用户要"好看一点的动效 / 控件"，需要从素材库挑现成的。
- **不用**：游戏 HUD / 菜单 → 用 `game-ui`；只想查某个品牌的完整设计规范 → 直接用 `design-md`。

## 工作流程（按顺序，别跳）

### 1. 先看清项目和需求

- 已有项目：先读框架（React / Vue / 原生 / 小程序）、现有颜色字体等设计变量、组件库和相邻页面，别推倒重来。
- 空白项目先问清（缺的才问）：① 平台与框架；② 要做哪几个页面 / 关键任务；③ 风格参考（品牌名、参考 App、明确不要的）；④ 约束（只用现有依赖、体积、深色模式、多语言）。
- 需求里没有页面清单时，先给 3~5 个核心页面的结构，再动手。

### 2. 定一套视觉方向（只选一套，别混）

- **用户点名品牌**（Apple、Stripe、Notion…）→ 环境里有 `design-md` skill 就按它来：读它目录下的 `collection/design-md/<品牌>/DESIGN.md`（定位方法看它的 SKILL.md）；没装就从 [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) 取 `design-md/<品牌>/DESIGN.md`（`git clone --depth 1` 即可）。颜色、字体、圆角、间距、阴影照文件来，不要混自己的审美。
- **用户没点名** → 从下面方向里挑 3 个，各一句话说气质和适合场景，让用户选；或按需求直接定一个并说明理由：
  - 黑白极简、几何风、新拟物、玻璃拟态 / 浮光、新粗野主义、弥散光、黏土、赛博霓虹、杂志排版、像素、手绘涂鸦、瑞士平面、Y2K、复古系统风（Win98 / XP / 老 Mac）；
  - 每种风格去哪找现成实现：复古系统风 → 98.css / XP.css / 7.css / NES.css / system.css；玻璃 / 霓虹 / 强动效 → Magic UI、Cult UI、Animata、React Bits；极简 / 几何 / 新拟物 → Origin UI、HyperUI、Uiverse Galaxy（详见第 3 步选库表）。本地已克隆夏夏库时，它按风格分了整期模板（16 几何、17 冰蓝拟物、18 黑白极简、19 新拟物、20 新粗野、21 弥散光、32 浮光；11 期另有 12 种风格对照），可当视觉参考。
- 定下方向后先写清 token（可直接写成 CSS 变量）：
  - 中性色（背景 / 卡片 / 分隔线 / 主次文字）、主色、成功 / 警告 / 危险色；
  - 字体最多 2 族（中文 1 + 西文数字 1），字号阶梯 ≤ 5 档，正文行高 1.4~1.6；**中文字体整包动辄几 MB**：优先系统字体栈，自带字体要子集化 / 按需加载并写 `font-display: swap`（详见 layout-and-feedback.md 第 3 节）；
  - 间距用 4 或 8 的倍数；圆角、阴影 / 描边各 2~3 档；
  - 动效：微交互 120~200ms，页面转场 250~350ms。
- 一套界面里不混两种风格（比如一边新拟物一边新粗野）。

### 3. 挑 1~2 个现成的控件 / 动效 / 素材（先按场景查候选库 → 本地夏夏库可选补充 → 自己写）

**① 默认：按场景 / 技术栈去候选库找**（**未随本仓库附带**，挑中后去官方仓库 / 官网获取；完整名单和许可见 [`references/candidates-and-licenses.md`](references/candidates-and-licenses.md)）：

| 需要什么 | 候选库（许可） |
| :--- | :--- |
| 原生页面的小控件、加载、悬停特效（HTML/CSS/JS 直接用） | Uiverse Galaxy（MIT，3000+ 小控件）；SpinKit、Loaders.css、css-loaders、Epic Spinners、Magic（MIT，纯 CSS/SVG 加载） |
| React + Tailwind / shadcn 项目的现成组件 | Magic UI、Animata、Cult UI、Origin UI（MIT）；HyperUI（MIT，Tailwind 模板）；React Bits、Animate UI（MIT + Commons Clause，不能单卖组件）；LeiBox（中文，MIT + Commons Clause） |
| 复古 / 怀旧系统风（Win98 / XP / 7 / 红白机 / 老 Mac） | 98.css、XP.css、7.css、NES.css、system.css（MIT） |
| 动画基础库 | Motion（原 Framer Motion）、AutoAnimate（MIT） |
| 图标 | Lucide（ISC）、Tabler、Phosphor、Heroicons、Bootstrap Icons、Iconoir（MIT）、Material Icons（Apache 2.0）、Simple Icons（CC0，商标仍受限） |
| 插画 / 头像 / 表情 / 照片 | unDraw、Open Doodles / Open Peeps / Humaaans（CC0）、DiceBear、Boring Avatars（MIT）、Fluent Emoji（MIT）、Pexels / Unsplash |
| 字体 | Google Fonts、Fontsource、霞鹜文楷 / 得意黑 / 思源（OFL 1.1）、MiSans、阿里巴巴普惠体 |

- 候选库按各自官方 README 接入（npm 安装 / 复制组件 / 外链 CSS 都行），**别用来路不明的搬运副本**；引入后记进项目的 `THIRD_PARTY_NOTICES.md`，并在第 5 步核许可。
- 技术栈不对口别硬上：Magic UI / Cult UI 是 React + Tailwind，原生 H5 / 小程序用 Uiverse 或纯 CSS 库；React Native / Flutter / 原生 App 只借鉴样式和手感，自己写。
- ⚠️ 点名避坑：Animate.css 已不是 MIT（Hippocratic 2.1）；Hover.css 商用要买授权；GSAP 在付费或内购产品里要商业授权；Float UI 不能单独分发组件；React95 的 MIT 不含微软 Windows 图片。

**② 可选补充：本地已克隆夏夏动效库时**（MIT；只覆盖网页 Canvas 控件这一类，**没克隆就跳过这步**）：

- 搜：`python3 scripts/find_asset.py <关键词>`（在本 skill 目录下跑；装到全局后是 `python3 ~/.claude/skills/app-ui/scripts/find_asset.py <关键词>`；支持 `--note 37`、`--notes` 看总览、`--interactive`）。完整清单和 API 见 [`references/xiaxia-controls.md`](references/xiaxia-controls.md)。
- 它擅长的是这几个别处不好找的控件：底部导航（37 `XiaxiaNav.*`）、下拉刷新（36 `XiaxiaPull.*`）、点赞（35 `XiaxiaLikes.*`）、旋钮（34 `XiaxiaKnobs.*`）、滑块（33 `XiaxiaSliders.*`）、加载（30 `drawLoading`）、时钟（31 `drawClock`）、浮光 Web Components（32）；开关（26）、进度条（27）、音量（28）、按钮（29）、键盘（22）、卡片（23）。
- 接入：解压 `xiaxia-motion-library/zips/<id>.zip` → 复制该组 `effect.js`（需要时加 `sound.js`、`style.css`、`vendor/`）→ **接口分期号，别一律当 `mount` 用**：33~37 期照包内 `README.md` 用 `mount(canvas, 选项)`、卸载 `destroy()`；30/31 期是全局 `drawLoading/drawClock(canvas, position, options)`；32 期是 Web Components；16~21 期是播放器包（`window.singleEffect.seek(秒)/play()/pause()`，20 期另有 `NeoEffect.draw(ctx, 原片秒数)`）；26~29 期整包 iframe 或照 README 改 `viewer.js`。再分发保留 `LICENSE.txt` 和 `vendor/` 第三方许可。
- zip 内部布局：1~28 期解压后文件在根目录，29~37 期在同名子目录（如 `37-nav-bookmark/effect.js`）；想一次拿全某期用整期包 `32-afterglow`、`33-sliders`、`34-knobs`、`35-likes`、`36-pull-refresh`、`37-bottom-nav`（不在 catalog 里）。
- 它是纯网页组件（Canvas 2D / Web Components）：H5、WebView、小程序 web-view、桌面网页可直接用；原生 App（Swift / Kotlin）只当视觉参考或自己重画。

**③ 都没有合适的就自己写**，别硬凑。

- **节制**：一屏最多 1~2 个强动效，别整页堆；动了要能用键盘和触屏操作；尊重 `prefers-reduced-motion`；装饰动效不能妨碍读信息。

### 4. 按 APP 交互与排版规则落地

细节和代码片段见 [`references/layout-and-feedback.md`](references/layout-and-feedback.md)。硬规则：

- **安全区**：顶部刘海 / 状态栏、底部 Home 指示条用 `env(safe-area-inset-*)`；底部导航 3~5 项放在拇指够得着的底部。
- **触控**：可点区域 ≥ 44×44pt（iOS）/ 48×48dp（Android），相邻目标间距 ≥ 8px；不要只有悬停才出现信息。
- **可读**：移动端正文 ≥ 15~16px；正文对比度 ≥ 4.5:1，大字和图形 ≥ 3:1；状态不能只靠颜色（加图标 / 文字 / 形状）。
- **状态齐全**：默认 / 悬停 / 聚焦 / 按下 / 禁用 + 加载 / 空 / 出错 / 成功；键盘焦点框必须看得见。
- **表单控件先选型**：别什么内容都塞进一个输入框——选项不到 5 个用单选框、5 个以上用下拉、要搜用自动补全；近期日期用日历范围、出生日期用年月日下拉；大概范围用滑块、精确数值用输入框或滑块旁配输入框；省市区这类有上下级的用级联；要填好几个值用标签输入。标签不能只靠 placeholder；限制（格式 / 大小 / 位数）提前写进帮助文字；校验等失焦再报，错误写在框下并说清怎么改；验证码要支持一次性粘贴和短信自动填入；必填项名字后标红色星号，大部分都必填时反过来只标"选填"。13 种常见控件的名字、一句提示词和避坑见 [`references/forms.md`](references/forms.md)。
- **桌面悬停子菜单**：鼠标斜着移向子菜单时别被沿途菜单项抢走——用「预测锥」（安全三角）：子菜单打开时用鼠标位置和子菜单近侧两角画三角形，锥内保持当前子菜单、出锥立即切换、锥内停住 300ms 再切换；只对鼠标生效，键盘和触控不变。写法见 [`references/layout-and-feedback.md`](references/layout-and-feedback.md) 第 2 节。
- **动效先叫对名字**：别只说"加点高级动画"——16 种常见动效（Spotlight 鼠标聚光灯、Scroll reveal 滚动显现、Border beam 边缘流光、Magnetic Button 磁吸按钮、Scrollytelling 滚动叙事、3D Tilt 倾斜、Text Scramble 文字解码、Shimmer 流光扫过、Parallax 视差滚动、Count up 数字递增、Hover lift 悬停上浮、Typewriter 打字机、Stagger 错峰动画、Marquee 跑马灯、Spring 弹性动画、Easing 缓动）的英文名、一句提示词（带时长 / 幅度 / 触发方式）、避坑和夏夏对应见 [`references/motion-glossary.md`](references/motion-glossary.md)。底线：微交互 100~200ms、弹窗 / 抽屉进出场 200~300ms；只动 `transform` / `opacity`；尊重 `prefers-reduced-motion`；一屏强动效 ≤ 2 个。
- **反馈组件选型**（打扰从轻到重）：tooltip → toast → alert → popconfirm → modal；长表单或要边看边改用 drawer；破坏性按钮写清动作（"删除订单"）；能撤销就用带"撤销"的 toast，不弹二次确认；填表弹窗点蒙层不要关。
- **文案**：动词 + 对象；出错说清怎么改；别用"确定 / 取消"当按钮名。
- **设置页**：一项一行、名称在左控件在右；别给整页再套一层大卡片；每组加组标题，组间留白 > 组内留白；删除 / 重置单独放最后一组；顺序填写的表单不用左右排，改成名称在上、输入框满行。
- 先能读、能点、能返回，再谈好看。手机优先，同时看一个宽屏不塌。

### 5. 商用许可（动代码前核一遍）

完整许可表和避坑见 [`references/candidates-and-licenses.md`](references/candidates-and-licenses.md)。要点：

**候选库（默认来源，逐个核）**

- **MIT / ISC / Apache 2.0**（多数组件库、图标库）：可商用，保留版权与许可文本（Apache 另留 `NOTICE`）。
- **MIT + Commons Clause ≠ MIT**（React Bits、Animate UI、LeiBox）：能放进产品商用，**不能单卖或再分发组件本身**；Float UI 的自定义许可同理。
- **CC0** 最省心（Open Doodles / Open Peeps / Humaaans、Simple Icons）；**CC BY 要署名**（Font Awesome Free 图标、Twemoji）；**CC BY-SA 要衍生同协议共享**（OpenMoji，闭源产品慎用）。
- ⚠️ 点名避坑：Animate.css 已不是 MIT（Hippocratic 2.1）；Hover.css 商用要买授权；GSAP 终端用户要付费时需买商业授权；Remix Icon 不能单卖图标包；unDraw 禁止 AI 训练和打包转卖；DiceBear 每个头像风格许可不同；字体逐个看授权（OFL 可嵌入、别单卖字体）。
- 用了就记进项目的 `THIRD_PARTY_NOTICES.md`：名称、来源链接、作者、许可、用法、署名文本、是否修改。

**本地夏夏库（可选来源，用了才看）**

- 原创代码 **MIT**：可改可商用；再分发保留版权和许可文本（包内 `LICENSE.txt`）。
- ⚠️ 第 20 期 6 个包的**建筑照片是 CC BY-SA**（`20-brut-concrete`、`creative`、`facade`、`peel`、`services`、`triptych`）：要署名且衍生作品同协议共享 → 闭源商业产品尽量换图。照片**不是独立图片文件，而是 WebP data URL 内嵌在 `media.js`**：换图改对应键的 base64 值并同步 README 署名；20 期另外 6 个包（`check`、`notice`、`poster`、`signal`、`wall-in`、`wall-out`）是自制 AI 配图，可随原创代码用。
- 包内 `vendor/` 的第三方库**各自 MIT，许可文件要一起带走**：React / ReactDOM / scheduler（1、3~8、11、14 期）、Three.js r180（2、12、13、14 期，20 期 7 包、21 期 9 包）、anime.js / tween.js / TSL / dancing-notes（14 期部分包）；第 24 期 PixelFX 也是 MIT。
- 第 23、25 期的包附 `Outfit` 字体（OFL 1.1，保留 `Outfit-OFL.txt`）。
- **25 期离线包本身零依赖**（纯 Canvas 2D + Web Audio）：GSAP / Motion / Lenis / Rive / Spline 只在原片里出现；只有你照着示范自己去装这些库，才要核各自许可。

拿不准：先别用，或明确告诉用户风险。

### 6. 自检与交付

- 至少看 3 个手机宽度（375 / 390 / 430）和 1 个宽屏：不溢出、不遮挡；底部导航不压内容；键盘弹出不挡输入框。
- 过一遍 `references/layout-and-feedback.md` 末尾的检查清单；想再严一点：有 `web-design-guidelines` / `impeccable` 就用它复检，没装且想用按「搭档 skill」一节装。
- 交付时列清楚：用了哪些素材（期号 + 组件 id）、各是什么许可、改了哪些文件、没做或待确认项。

## 搭档 skill（用到再装）

下面这些不是必须的，本 skill 自带规则能独立跑完。用到哪一项、环境里又没有（技能列表里看不到）时，先按表里的命令装，或者告诉用户装；装完重开会话生效，装不上（如豆包客户端）就跳过，按本 skill 自带规则做。

| 什么时候用到 | skill | 没装时怎么装 |
| :--- | :--- | :--- |
| 用户点名品牌风格（Apple、Stripe、Notion…）；弹层 / 反馈选型要更细的规则 | `design-md` | 没有公开安装包：直接取 [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) 里的 `design-md/<品牌>/DESIGN.md` 当规范（见第 2 步；弹层 / 反馈选型另见它的 `references/ui-feedback-components.md`） |
| 做完界面复检、想更严（可选） | `web-design-guidelines` | `npx skills add vercel-labs/agent-skills --skill web-design-guidelines -g` |
| 深度审设计 / 精修（可选） | `impeccable` | `npx impeccable install` |

- 其他配合：图表 → `dataviz`；游戏界面 → `game-ui`。

## 参考文件

- [`references/candidates-and-licenses.md`](references/candidates-and-licenses.md)：**默认先看这份**——按场景选库（组件、复古 CSS、图标、插画、字体…）+ 各库许可速查与避坑；末尾附本地夏夏库的许可。
- [`references/layout-and-feedback.md`](references/layout-and-feedback.md)：APP 版式 / 触控 / 对比度 / 状态 / 反馈 / 动效 / 无障碍规则与自检清单。
- [`references/forms.md`](references/forms.md)：13 种表单控件选型与一句提示词（浮动标签、验证码方格、拖拽上传、日期范围、滑块、自动补全、级联、标签输入、密码框、下拉、校验报错、帮助文字、必填星号）。
- [`references/motion-glossary.md`](references/motion-glossary.md)：16 种常见 UI 动效的英文名、一句提示词、避坑和夏夏对应（Spotlight、Scroll reveal、Border beam、Magnetic Button、Scrollytelling、3D Tilt、Text Scramble、Shimmer、Parallax、Count up、Hover lift、Typewriter、Stagger、Marquee、Spring、Easing）。
- [`references/xiaxia-controls.md`](references/xiaxia-controls.md)：**可选**——本地克隆了夏夏库才用得上：控件总表、API 速查、每期款名、接入模板。
