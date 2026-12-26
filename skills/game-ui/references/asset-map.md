# 游戏 UI 素材地图

**默认按游戏界面元素去候选库找素材**（第一节，⚠️ 未随本仓库附带，用前自己去官方获取并核对许可）。本地若已克隆 [xiaxia-motion-library](https://github.com/xiaxia-motion/xiaxia-motion-library)（夏夏动效库），第二节是它的用途映射与接入 API（**可选补充**，没克隆就跳过）。

## 一、按游戏界面元素选候选库（默认先看这里）

下面只列游戏 UI 常用的（许可核对日期 2026-12-26）；APP 向候选见 [`app-ui` 的 `references/candidates-and-licenses.md`](../../app-ui/references/candidates-and-licenses.md)。挑中哪个 → 去官方仓库 / 官网下载，核对包内 `LICENSE` / `SOURCE.md` 再引入，别用来路不明的搬运包。

### 先按游戏界面元素挑库

| 要做的界面元素 / 素材 | 优先看 | 下面哪张表 |
| :--- | :--- | :--- |
| 像素风整套 UI（按钮、面板、边框、图标） | Kenney UI Pack（CC0）、Ninja Adventure（CC0）、Tiddybub 2d-assets 的 ui 93 包（自称 CC0，抽验 `SOURCE.md`）、0x72 DungeonTileset II（CC0） | 2D / 像素 / UI 素材包 |
| 技能 / 武器 / 装备 / 状态图标 | game-icons/icons（CC BY 3.0，要署名）；通用图标 Phosphor / Lucide 等（MIT，见 app-ui） | 图标 / 字体 + app-ui 候选表 |
| 复古系统风（老 PC / 红白机 / 老 Mac） | 98.css、XP.css、7.css、NES.css、system.css（MIT；React95 别用微软 Windows 图片） | 图标 / 字体 + app-ui 候选表 |
| 网页游戏 / React 的动效菜单、弹窗 | Cult UI、Magic UI、Animata、HyperUI、Uiverse Galaxy（MIT）；React Bits、Animate UI（MIT + Commons Clause） | app-ui 候选表 |
| 像素角色 / 场景 / 动画 | Kenney、Ninja Adventure、Sunny Land（CC0，配乐另署名）、Tiddybub 2d-assets | 2D / 像素 / UI 素材包 |
| 3D 模型 / 贴图 / HDRI | KayKit、Quaternius（CC0 为主）、Poly Haven、ambientCG、ShareTextures（CC0） | 3D / 贴图 / 公共领域 |
| 音效 / UI 音 / 短 BGM | Kenney 音频、Sonniss GDC 2026、free-sfx-library、Meta Open Sound、SoundKit、homebrew_vgm（CC0）；Incompetech（CC BY 4.0 要署名） | 音频 |
| 字体 | Google Fonts、霞鹜文楷 / 得意黑 / 思源（OFL 1.1）、MiSans、阿里巴巴普惠体；像素字体逐个核许可 | 图标 / 字体 |
| 网页 Canvas 控件（血条、加载、旋钮、滑块、底部导航…） | 本地已克隆的夏夏动效库（**可选**，见第二节） | 本文第二节 |

选库顺序：先按这张表去官方渠道拿候选库素材 → 本地有夏夏库时可再搜一两个网页控件补位 → 都没有就自己画 / 自己写。

### 2D / 像素 / UI 素材包

| 名称 | 里面有什么 | 许可 / 注意 |
| :--- | :--- | :--- |
| Tiddybub/2d-assets | 1102 个 2D 素材包（含 ui 93、fantasy 249、sci-fi 529、characters 29、effects 21…），每包附 `SOURCE.md` | 自称全部 **CC0**；批量用前抽验几包 `SOURCE.md` |
| Kenney（kenney.nl/assets） | 2D / 3D / UI / 音频 / 贴图 / 像素，4 万+ 素材（UI Pack 430 文件） | **CC0** ✅ 金标准，商用最省心 |
| game-icons/icons | 4000+ 游戏 SVG 图标（技能、武器、装备…） | **CC BY 3.0**：可商用，要署名 |
| Ninja Adventure Asset Pack | 像素忍者 RPG：角色、场景、UI、音效 | **CC0** ✅（免署名） |
| 16x16 DungeonTileset II | 16×16 地牢瓦片 + 角色 | **CC0** ✅ |
| Liberated Pixel Cup（LPC） | 老牌开源像素素材库 + 角色拼装器 | 美术 **CC BY-SA 3.0 + GPLv3 双许可**：要署名 + 衍生同协议共享；拼装器代码 GPL-3.0 |
| Sunny Land（ansimuz） | 像素平台跳跃素材 | OpenGameArt 页面标 **CC0**；⚠️ 包内配乐要署名 Pascal Belisle；认准 OpenGameArt 页面，itch 页只写 Free |
| awesome-pixel-art / spritecook-free-game-assets | 像素工具 / 素材索引；免费 CC0 游戏素材 | 列表 **CC0**；素材 **CC0** |
| Papyszoo/CC0-Public-Domain-Sprites | CC0 精灵 / 瓦片 / UI 合集（多为 Kenney） | CC0；价值一般 |
| Pixel Frog（pixelfrog-assets.itch.io） | 像素角色 / 场景 | 免费 / 付费混合，看各包条款 |
| Huu-Yuu/PixelSRPG-Forge | 像素 SRPG 角色、地形、特效、UI、音效 | 自报 MIT，**来源不明素材多 → 商用前逐张核实，别整包用** |
| OpenGameArt | 精灵、瓦片、音效、音乐 | **每个素材许可不同**，逐个看 |

### 3D / 贴图 / 公共领域

| 名称 | 里面有什么 | 许可 / 注意 |
| :--- | :--- | :--- |
| Quaternius | 低模 3D 角色 / 怪物 / 城市 / 动画 | 以 CC0 为主，看包页 |
| Poly Haven | HDRI、PBR 贴图、3D 模型 | **CC0** ✅ |
| ambientCG | 1500+ PBR 材质、HDRI、模型 | **CC0** ✅ |
| KayKit | 低模角色、地牢、森林、平台跳跃包 | 页面写明 **CC0**；别原样转卖 |
| ShareTextures | CC0 PBR 贴图 + 模型 | **CC0** ✅ |
| M3-org/base-meshes | 灰盒 / 基础人体网格 | **CC0** ✅ |
| Smithsonian Open Access | 博物馆开放藏品（含 3D、图片） | **CC0** ✅（仓库 LICENSE 为 CC0-1.0） |
| The Met Open Access | 大都会博物馆开放藏品图片与数据 | **CC0** ✅ |
| NASA 3D Resources | 3D 模型、贴图 | 一般不受美国版权保护；NASA 徽标受保护，按 NASA 媒体规范，别暗示背书 |
| Blender Studio | 开源电影工程资产 | 新片《Charge》资产 **CC0 1.0**；其他逐片看 |
| Kimbatt/cc0-textures | CC0 PBR 贴图种子合集 | 打包的是 CC0 贴图 |
| 3d-resources / awesome-GameDev-tool | 3D、VFX、游戏开发资源 / 工具索引 | 列表 CC0-1.0 |
| Rare-Works/game-assets | MCP 服务器：找免费游戏美术并核许可 | 工具 MIT |

### 音频

| 名称 | 里面有什么 | 许可 / 注意 |
| :--- | :--- | :--- |
| Kenney 音频包 | 游戏 / UI 音效 | **CC0** ✅ |
| Sonniss GDC 2026 Game Audio Bundle | 7.47 GB+ 高质量音效（分 zip） | 官方写明：**免署名、可商用、不限项目、终身可用**（下载前读 License Agreement） |
| free-sfx-library（Robj1925） | 7863 个音效，约 2.07 GB | 全部 **CC0 / 公有领域 / Unlicense**，免署名 ✅（在线可听） |
| Meta Open Sound | 钢琴 / 吉他 / 贝斯 + 289 个游戏 / VR 音效 | 乐器 **CC0**；**Oculus Audio Pack 是 CC BY 4.0（要署名）** |
| SoundKit（soundza） | 250 个 CC0 音效 + 音乐底床 | 音频 **CC0**；代码 MIT |
| homebrew_vgm | 复古游戏短乐句 / 号角音 | **CC0**（署名可选） |
| Incompetech（Kevin MacLeod） | 大批 BGM | **CC BY 4.0**：按页面格式署名 |
| Freesound | 社区音效 | **每个声音许可不同**（有 CC BY-NC 不能商用），逐个看 |
| Mixkit | 免费音效 / BGM / 视频 / 插画 | **按素材类型分 Free / Restricted License**，下载前看清 |
| OpenGameArt 音频 | 社区音效 / BGM | 每个素材许可不同 |
| ⚠️ BBC Sound Effects | BBC 音效库 | 个人 / 教育免费；**商用要买授权** |
| ⚠️ FreePD | 原公有领域音乐站 | 2025 年已永久停站，别照旧教程去下 |

### 图标 / 字体（游戏 UI 常用）

- 图标：game-icons（**CC BY 3.0 要署名**）；Phosphor Icons、Heroicons、Bootstrap Icons、Iconoir（**MIT**）；Font Awesome Free（图标 **CC BY 4.0 要署名**，字体 OFL，代码 MIT）；Simple Icons（**CC0**，商标仍受限）；Material Design Icons（Apache 2.0）。
- 字体：Google Fonts（多为 OFL / Apache，逐字体看）；霞鹜文楷、得意黑 Smiley Sans、思源黑体（**OFL 1.1**）；MiSans、阿里巴巴普惠体（官网称免费商用）；站酷字库（每个字体授权范围不同）；`wordshub/free-font`、`dengcao/free-fonts`（合集，逐个核原授权）。
- 图标 + 字体使用前都按 `references/licenses.md` 核对署名与再分发条件。

## 二、可选本地来源：夏夏动效库（克隆了才用）

只有本地已克隆夏夏库时才看这一节。位置：默认仓库根目录 `xiaxia-motion-library/`（没克隆就在仓库根目录跑 `git clone --depth 1 https://github.com/xiaxia-motion/xiaxia-motion-library xiaxia-motion-library`），也可用环境变量 `XIAXIA_LIB` 或 `--lib` 指到别处。
搜索：`python3 skills/find_asset.py <关键词>`（在本仓库根目录跑；装到全局后可用 `python3 ~/.claude/skills/game-ui/../find_asset.py <关键词>`；支持 `--note 37`、`--notes`、`--interactive`、`--json`）。
数据：`catalog.json`（352 条：`note`、`id`、`name`、`interaction`、`hasInteractiveSubpage`、`zip`、`sourceFile`、`notePage`、`tools`、`implementation`、`onlineSource`、`liveUrl`、`durationSeconds`）；说明：`notes/note-XX.md`；离线包：`zips/<id>.zip`；源码：`source/<id>.js`。
整期打包 zip（一次拿全该期，不在 catalog 里）：`32-afterglow`、`33-sliders`、`34-knobs`、`35-likes`、`36-pull-refresh`、`37-bottom-nav`。zip 内部布局：1~28 期文件在根目录，29~37 期在同名子目录（如 `37-nav-bookmark/effect.js`），32 期在 `32-glow-*/`。

### 用途 → 期号

| 游戏界面用途 | 去哪期找 | 数量 | 备注 |
| :--- | :--- | :---: | :--- |
| 血条 / 经验条 / 蓄力条 / 读条 | 27 进度条（10 种材质）、32 浮光 `ag-progress`、17/18/19/20 的 progress | 10+ | 27 期是 Canvas 2D 整包；32 期是 Web Component |
| 加载 / 过场等待 | 30 加载动画（10 种）、32 `ag-progress` / `ag-timer` | 10+ | 30 期 `drawLoading(canvas, position, options)` |
| 倒计时 / 计时器 / 时钟 | 31 时钟（10 种）、32 `ag-timer` / `ag-clock`、16 `16-geo-timer` | 10+ | 31 期 `drawClock(canvas, position, options)` |
| 音量 / 设置滑杆 | 28 音量（10 种）、33 滑块（10 种）、32 `ag-slider`、34 旋钮（10 种） | 30+ | 33/34 期有统一 `mount` API |
| 菜单按钮 | 29 按钮（10 种）、16~19 每期的 button、20 `20-brut-button`、21 `21-diffuse-charge`、32 `ag-heart` 等 | 10+ | 29 期是整包；含"碎纸机删除""重力回弹"等适合游戏的动作 |
| 主菜单 / 设置 / 选关 / 弹窗 | 16 几何 15 件套、17 冰蓝拟物 16 件套、18 黑白极简 14 件套、19 新拟物 14 件套、20 新粗野 37 组、21 弥散光 9 组、32 浮光 16 种 | 100+ | 17 期有确认弹窗 / 下拉 / 复选 / 单选 / 日期 / 搜索 / toast；18 期有对话框 / 菜单 / 列表；19 期有音频控制台 / 滚轮日期 |
| 开关 / 设置项 | 26 开关（10 种）、17 `17-ice-switch`、18 `18-mono-switch`、19 `19-neumorph-switch`、20 `20-brut-switch`、32 `ag-switches` | 10+ | 26 期含像素掌机、拉绳台灯、机械翻牌等 |
| 摇杆 / 旋钮 / 档位 | 34 旋钮（10 种）、21 `21-diffuse-dial`、04 旋转拨盘 / 磁吸任务、07 滑杆 | 10+ | 34 期 `XiaxiaKnobs.<key>.mount`，`value` 0~1 |
| 移动端标签栏 / 底部导航 | 37 底部导航（10 种）、18 `18-mono-tabs`、16 `16-geo-pager`、20 `20-brut-tabs` | 10+ | 37 期 `XiaxiaNav.<key>.mount` |
| 排行榜下拉刷新 / 列表 | 36 下拉刷新（10 种）、16 `16-geo-list`、18 `18-mono-results`、19 `19-neumorph-results` | 10+ | 36 期 `XiaxiaPull.<key>.mount`，`onRefresh` 可返回 Promise |
| 点赞 / 收藏 / 连击计数 | 35 点赞（10 种）、`21-diffuse-like`、32 `ag-heart`；`15-favorite` / `15-star-rating` 只作演示参考（不可操作） | 10+ | 35 期 `XiaxiaLikes.<key>.mount`；适合"好评/点赞/连击"类交互 |
| 卡片 / 背包格 / 选卡 / 抽卡 | 23 卡片 6 种（`23-card-swap` 堆叠换卡、`23-card-arc` 弧形焦点、`23-card-tech` 悬停卡…，都可交互）、`03-rm17-02` 叠卡换位、`06-rm01-01` 环形散开；`20-brut-deal` 发牌只作演示参考 | 6+ | 17 期没有卡片包；23 期另有环形滑廊、聚光轮播、定价卡 |
| 虚拟键盘 / 输入 | 22 键盘（5 种）、32 `ag-input`、17 `17-ice-search`、18 `18-mono-search` | 5+ | 22 期支持点击键帽和电脑实体键盘 |
| 像素 / 街机风 | 24 像素打斗引擎（含 16-bit 街机 HUD）、26 `pixel`、27 `lego`、35 `pixel`、30 `flip`/`blocks`、33 `blocks`、34 `gear` | — | 24 期是纯代码实时像素渲染引擎（384×288，60fps），可参考 HUD 与像素渲染 |
| 复古 / 怀旧风 | 15 复古橡皮管（13 组）、22 打字机键盘、31 辉光管 / 点阵 / 翻转沙漏、28 复古分贝针表 | 13+ | 15 期有戏票、验票章、星级评分、下拉刷新等 |
| 现代 / 玻璃 / 霓虹 | 32 浮光 16 种、21 弥散光 9 种、17 冰蓝拟物 16 种、33 `wave` / `lens`、34 `vinyl` / `amplifier`、27 `liquid` / `cyber` | 50+ | 32 期含 WebGL 玻璃背光，无 WebGL 自动回落 CSS 渐变 |
| 极简 / 几何 / 新拟物 / 新粗野 | 16 几何 15 种、18 黑白极简 14 种、19 新拟物 14 种、20 新粗野 37 组（13 组可操作） | 50+ | 20 期带建筑摄影（CC BY-SA，闭源慎用） |
| 过场 / 转场 / 动效参考 | 25 8 款前端动效工具示范、01~09 交互动效、12~14 粒子变形 | — | 25 期含 Motion、Lenis、GSAP、Rive、Spline、Paper Shaders、NumberFlow、Sonner + Vaul 示范；带中文 AI 速查提示词 |

### 接口速查（哪些能直接挂，哪些只能整包用）

**A. 有统一 `mount` / 绘制函数（最适合网页游戏接入）**

| 期号 | 接口 | 要点 |
| :---: | :--- | :--- |
| 37 底部导航 | `XiaxiaNav.<key>.mount(canvas, { initial, compact, transparent, reducedMotion, onChange(index, item), onReselect() })` | 1440×1080；贴底用 1440×600 + `compact:true, transparent:true`；`select(i)`、`index`、`name`、`reset()`、`destroy()` |
| 36 下拉刷新 | `XiaxiaPull.<key>.mount(canvas, { onRefresh({index, signal}), onState, onError, onComplete })` | 4:3；进度 ≥ 0.79 触发；`onRefresh` 可返回 Promise；`refresh()/reset()/destroy()` |
| 35 点赞 | `XiaxiaLikes.<key>.mount(canvas, { onState, onChange(value), onComplete(value) })` | 4:3；`tap()/press()/release()/reset()/destroy()` |
| 34 旋钮 | `XiaxiaKnobs.<key>.mount(canvas, { value, onInput(v), onChange(v) })` | 4:3；`value` 0~1；`destroy()` |
| 33 滑块 | `XiaxiaSliders.<key>.mount(canvas, { value, onInput(v), onChange(v) })` | 1200×900；双头用 `XiaxiaSliders.range` 传数组；`destroy()` |
| 30 加载 | `drawLoading(canvas, position, options)` | 4:3；position 0~1（最后 1/4 是完成动作）；`{labels:false, transparent:true}`；全局函数，多个同用放 iframe |
| 31 时钟 | `drawClock(canvas, position, options)` | 4:3；`{labels:false, transparent:true}`；读数是动画进度，不是系统时间 |
| 32 浮光 | Web Components：`<ag-stage palette="..."><ag-picker ...></ag-picker></ag-stage>` + `effect.js` | 16 个元素：`ag-picker / ag-slider / ag-switches / ag-player / ag-motifs / ag-calendar / ag-segment / ag-export / ag-heart / ag-input / ag-checklist / ag-progress / ag-timer / ag-stepper / ag-clock / ag-select` |

**款名（按包 id 后缀，API 里的 `<key>`）**

- 37：`label` 伸缩标签、`island` 浮岛让位、`spring` 弹线落点、`lens` 磨砂透镜、`flip` 翻面选中、`orbit` 环轨居中、`bookmark` 抽屉书签、`spotlight` 聚光追踪、`split` 双岛开合、`ink` 墨滴相连
- 36：`jelly` 果冻拉环、`duck` 小鸭冲浪、`cat` 猫咪钓鱼、`lamp` 拉绳开灯、`capsule` 扭蛋掉落、`coffee` 咖啡萃取、`rocket` 弹弓火箭、`rainbow` 雨后彩虹、`vinyl` 黑胶打碟、`frog` 青蛙吃币
- 35：`jelly` 果冻爆赞、`pixel` 像素暴击、`paw` 猫爪盖章、`neon` 霓虹通电、`flip` 翻牌破万、`water` 水滴灌心、`spring` 弹簧拇指、`arrow` 一箭穿心、`beads` 磁珠聚心、`hold` 长按连赞
- 34：`detent` 磁吸换挡、`jelly` 果冻回弹、`aperture` 光圈收放、`gear` 齿轮卡位、`capsule` 扭蛋机、`temperature` 冷暖调温、`amplifier` 复古音响、`flywheel` 惯性飞轮、`vinyl` 黑胶搓盘、`windup` 发条上弦
- 33：`wave` 音浪滑块、`elastic` 橡皮筋、`lens` 玻璃刻度、`mood` 心情滑块、`snap` 磁吸档位、`temperature` 水滴调温、`daylight` 日夜调光、`blocks` 积木撞击、`range` 双头滑块、`gravity` 重力滑块
- 30：`dots` 弹跳三点、`ring` 流光圆环、`jelly` 果冻吞球、`tape` 磁带缓冲、`flip` 机械翻页、`water` 水滴注满、`blocks` 积木拼合、`radar` 雷达扫描、`petals` 花瓣绽放、`rocket` 火箭发射
- 31：`bounce` 弹跳秒针、`flip` 机械翻页、`sunrise` 日出时钟、`orbit` 星轨时钟、`nixie` 辉光管钟、`matrix` 点阵时钟、`hourglass` 翻转沙漏、`watch` 机械腕表、`cuckoo` 布谷鸟钟、`alarm` 撞色闹钟
- 29 按钮：`plane` 弥散纸飞机、`dodge` 傲娇躲猫猫、`glass` 液态玻璃、`shred` 碎纸机删除、`mercury` 水银分身、`balloon` 气球连击、`daynight` 一键昼夜、`slam` 重力回弹、`magnet` 弹力磁吸、`blackhole` 黑洞吞噬
- 28 音量：`subwoofer`、`braun`、`spectrum`、`brutal`、`string`、`glass`、`dbmeter`、`louvers`、`fader`、`fork`
- 27 进度条：`liquid`、`fuse`、`zipper`、`ink`、`lego`、`laser`、`flap`、`magma`、`jelly`、`cyber`
- 26 开关：`apple`、`jelly`、`sky`、`glass`、`metal`、`lamp`、`brutal`、`pixel`、`flap`、`cyber`

**B. 整包接入（没有统一 mount 接口）**

- 26 开关、27 进度条、28 音量、29 按钮：每包 `effect.js` + `viewer.js` + `sound.js` + `index.html`；`effect.js` 导出绘制函数（如 26 期 `window.SwitchEffect`、29 期 `window.drawButton`），交互在 `viewer.js`。二选一：整包 iframe 嵌入，或复制整包照 README 改 `viewer.js`。
- **16~19 期**：每包 `effect.js` + `player.js` + `settings.js` + `index.html`，交互入口在 **`interactive/index.html` + `interactive/controls.js`**；用 `window.singleEffect.seek(秒)` / `play()` / `pause()` 接进度。二选一：iframe 嵌入，或复制 `effect.js` 照 `interactive/controls.js` 接自己的输入。
- **20 期**：**没有 `interactive/` 目录**，37 组里 13 组可直接在 `index.html` + `player.js` 里操作；7 组带 `vendor/three.js`，12 组带 `media.js`（图片以 WebP data URL 内嵌）。播放器接口 `NeoEffect.ready()` → `NeoEffect.draw(ctx, 原片秒数)`，也可用 `window.singleEffect`。
- **21 期**：`controls.js` + `viewer.js` + `vendor/three.js` 都在包的**顶层**（不在子目录），9 组都可交互。
- 22 键盘、23 卡片、25 工具示范：`effect.js` + `settings.js` + `sound.js` + `viewer.js`，同上。**25 期离线包本身零依赖**（GSAP / Motion / Lenis / Rive / Spline 等只出现在原片里）；只有你照着示范自己去装这些库，才要核各自许可。
- 10~20 期播放器包：`player.js` + `settings.js`（15 期另有 `atlas.js`）播放时间线，适合当视觉参考或 iframe 嵌入；交互实现可参考包内源码。15 期 13 组都是演示片（`interaction=false`），别当可点控件推荐。
- 24 期：完整像素引擎源码，可整包研究 / iframe 嵌入；不要直接把它的像素素材当通用素材复用（它是独立完整作品）。

**接入模板（网页 / Canvas 游戏里）**

```js
// 33 期滑块：mount 到 canvas，用回调驱动游戏设置
const s = XiaxiaSliders.wave.mount(canvas, {
  value: 0.7,
  onInput(v) { setMasterVolume(v); },   // 拖动中
  onChange(v) { saveSetting('volume', v); } // 松手 / 键盘调整完
});
// 销毁：s.destroy();
```

**引擎差异（重要）**

- **HTML5 / Web（Canvas、Phaser、Pixi、Cocos 的网页 / WebView 层）**：可以直接用 `effect.js` 的 Canvas 组件（canvas 用 CSS 尺寸适配，注意 `devicePixelRatio`）；DOM / Web Component（32 期）用 HTML 覆盖层。
- **Godot / Unity / 原生**：夏夏组件不能直接当控件用；把它的外观、配色、动效曲线当参考，自己在引擎里用 NinePatch / 精灵 / 主题重画。原创代码 MIT，重画没问题；不要额外复制包内未获授权的第三方素材（如第 20 期的 CC BY-SA 建筑照片）；保留 `LICENSE.txt` 更稳。
- 像素游戏：夏夏的像素组件（24 期等）本身按 384×288 等逻辑尺寸渲染，嵌入时用**整数倍**放大，别让浏览器做小数缩放。

### 接入注意

- 保留包内 `LICENSE.txt`；声音由 Web Audio 合成（默认关闭），**不含商用配乐**（24 期配乐 / 配音也是代码生成与离线 AI 音色，零外部版权依赖）。
- 第 20 期 6 个包含 CC BY-SA 建筑摄影（`20-brut-concrete`、`creative`、`facade`、`peel`、`services`、`triptych`）；闭源游戏别直接用这几张图。**照片不是独立图片文件，而是 WebP data URL 内嵌在 `media.js`**：换图要改 `media.js` 里对应键的 `data:image/webp;base64` 值，并同步更新包内 README 的署名。20 期另外 6 个带 `media.js` 的包（`check`、`notice`、`poster`、`signal`、`wall-in`、`wall-out`）是栏目自制 AI 配图，可随原创代码用。
- **包内 `vendor/` 第三方库各自 MIT，许可文件要一起带走**：React / ReactDOM / scheduler（1、3~8、11、14 期等旧包）、Three.js r180（2、12、13、14、20、21 期部分包）、anime.js / tween.js / dancing-notes / tsl（14 期部分包）、PixelFX（24 期，另附 `pixelfx-NOTICE.md`）。搬进 Godot / Unity 只重画外观时不需要这些库，但别把它们的代码顺手拷进工程。
- 第 23 / 25 期含 `Outfit-Bold.ttf`（OFL 1.1，附 `Outfit-OFL.txt`），保留许可文件。
- **减少动态效果**：全库都读系统 `prefers-reduced-motion`（播放器包在 reduce 时默认从暂停开始，交互组件减弱或关掉动画）；但"跟随系统"不等于产品有开关，游戏设置里仍要给用户一个"减弱动态效果"选项，并自己检查装饰动效。
