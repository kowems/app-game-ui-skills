# 游戏方向：素材来源与商用许可速查

依据：各库官方仓库 / 官网原文（核对日期 2026-12-26）。游戏素材常涉及二次整理与再分发，上线前建议再核一遍原页面。

**默认从候选库找素材**（第二节）；本地若已克隆夏夏动效库，它的许可在第五节（可选来源）。

## 一、常见许可一眼看懂

| 许可 | 能商用吗 | 要署名吗 | 还有啥义务 | 典型素材 |
| :--- | :---: | :---: | :--- | :--- |
| **CC0** / 公有领域 | 能 | 不用 | 无（部分网站要求别原样转卖） | Kenney、Ninja Adventure、0x72、Sonniss、Poly Haven |
| **CC BY 4.0 / 3.0** | 能 | **要** | 写清作者、来源、许可、是否修改 | game-icons（3.0）、Incompetech、Twemoji、Oculus Audio Pack |
| **CC BY-SA** | 能 | **要** | **衍生作品必须同协议共享**（闭源游戏慎用） | LPC 美术、OpenMoji、夏夏第 20 期照片 |
| **MIT / ISC / Apache 2.0** | 能 | 保留版权与许可文本（Apache 另有 NOTICE） | 软件代码为主 | Kenney 部分工具、Phosphor Icons、夏夏 |
| **OFL 1.1** | 能（字体） | 保留许可文件 | 不改字体名再发布；不单独卖字体 | 思源黑体、霞鹜文楷、得意黑、Outfit |
| **GPL-3.0** | 能 | 要 | 衍生软件也要 GPL 开源（和闭源游戏不兼容） | LPC 角色拼装器代码 |
| **CC BY-NC** | **不能商用** | — | 仅非商业用途 | Freesound 部分声音、OpenGameArt 部分素材 |
| **自定义 / 其它** | 看条款 | 看条款 | 常见限制：不能单独转卖素材包 | Remix Icon、Float UI、unDraw、Mixkit、BBC |

## 二、候选库许可速查（默认来源；⚠️ 未随本仓库附带，用前自己去官方获取并核对）

下面只是调研时记下的许可速查，**本仓库没有附带这些库的代码或素材**。要用某个库 → 去它的官方仓库 / 官网下载，按对应许可引入项目；拿不准就别用。按界面元素挑库见 [`asset-map.md`](asset-map.md) 第一节。

### 2D / 像素 / UI 素材

| 名称 | 许可 | 注意 |
| :--- | :--- | :--- |
| Kenney（kenney.nl/assets） | **CC0** ✅ | 2D / 3D / UI / 音频 / 贴图 / 像素，4 万+ 素材；游戏 UI 首选 |
| Tiddybub/2d-assets | 自称 **CC0** | 1102 个 2D 包（ui 93 包）；每包有 `SOURCE.md`，批量用前抽验几包 |
| Ninja Adventure Asset Pack | **CC0** ✅ | 像素 RPG 角色 / 场景 / UI / 音效 |
| 16x16 DungeonTileset II | **CC0** ✅ | 地牢瓦片 + 角色 |
| Sunny Land（ansimuz） | **CC0**（OpenGameArt 页面） | ⚠️ 包内配乐要署名 Pascal Belisle；itch 页只写 Free，认准 OpenGameArt |
| Liberated Pixel Cup（LPC） | 美术 **CC BY-SA 3.0 + GPLv3 双许可**；拼装器代码 GPL-3.0 | 要署名 + 衍生同协议共享；别直接拿进闭源游戏 |
| game-icons/icons | **CC BY 3.0** | 4000+ SVG 图标；可商用，**要署名** |
| 98.css / XP.css / 7.css / NES.css / system.css | **MIT** ✅ | 怀旧游戏菜单 / 弹窗 UI 很顺手；React95 的 MIT **不含微软 Windows 图片** |
| Pixel Frog（pixelfrog-assets.itch.io） | 免费 / 付费混合 | 看各包条款 |
| OpenGameArt | **每个素材许可不同** | 逐个看（CC0 / CC BY / CC BY-SA / GPL / NC） |
| SpriteCook/spritecook-free-game-assets | **CC0** ✅ | 原型 / game jam 素材 |
| Papyszoo/CC0-Public-Domain-Sprites | **CC0** | 多为 Kenney 等合集，价值一般 |
| ⚠️ Huu-Yuu/PixelSRPG-Forge | 自报 MIT | 含 3 万多张来源不明素材 → 商用前逐张核实，别整包用 |

### 3D / 贴图 / 公共领域

| 名称 | 许可 | 注意 |
| :--- | :--- | :--- |
| Poly Haven、ambientCG、ShareTextures | **CC0** ✅ | HDRI / PBR 贴图 / 3D 模型 |
| KayKit | **CC0** ✅ | 低模角色 / 地牢 / 森林 / 平台跳跃；别原样转卖 |
| Quaternius | 以 **CC0** 为主 | 看具体包页 |
| M3-org/base-meshes | **CC0** ✅ | 灰盒 / 基础人体网格 |
| Smithsonian Open Access、The Met Open Access | **CC0** ✅ | 博物馆开放藏品（含 3D / 图片） |
| NASA 3D Resources | 一般不受美国版权保护 | NASA 徽标 / 标识受保护；按 NASA 媒体规范，别暗示背书 |
| Blender Studio | 新片《Charge》**CC0 1.0**；其他逐片看 | 订阅下载 |
| 3d-resources、awesome-GameDev-tool | 列表 **CC0-1.0** | 资源 / 工具索引 |
| Rare-Works/game-assets | 工具 **MIT** | MCP 服务器，帮你找免费美术并核许可 |

### 音频

| 名称 | 许可 | 注意 |
| :--- | :--- | :--- |
| Kenney 音频包 | **CC0** ✅ | 游戏 / UI 音效 |
| Sonniss GDC 2026 Game Audio Bundle | 官方写明 **免署名、可商用、终身** | 7.47 GB+；下载前读 License Agreement |
| free-sfx-library（Robj1925） | **CC0 / 公有领域 / Unlicense** ✅ | 7863 个音效，约 2.07 GB |
| Meta Open Sound | 乐器 **CC0**；**Oculus Audio Pack CC BY 4.0** | 289 个游戏 / VR 音效；Oculus 包要署名 |
| SoundKit（soundza） | 音频 **CC0**；代码 MIT | 250 个音效 + 音乐底床 |
| homebrew_vgm | **CC0** | 复古游戏短乐句 / 号角音 |
| Incompetech | **CC BY 4.0** | 要按页面格式署名 |
| Freesound | **每个声音不同**（有 CC BY-NC） | 逐个看；NC 不能商用 |
| Mixkit | 按类型 **Free / Restricted** 两档 | 下载前看清 |
| ⚠️ BBC Sound Effects | 个人 / 教育免费；**商用要买授权** | 别当免费商用库 |
| ⚠️ FreePD | 2025 年已永久停站 | 别照旧教程去下 |

### 图标 / 字体

- 图标：game-icons（**CC BY 3.0**）；Phosphor / Heroicons / Bootstrap Icons / Iconoir（**MIT**）；Font Awesome Free（图标 **CC BY 4.0**，字体 OFL，代码 MIT）；Simple Icons（**CC0**，商标仍受限）；Material Design Icons（Apache 2.0）；Remix Icon（自定义许可，不能单卖图标包）。
- 字体：Google Fonts（多为 OFL / Apache，逐字体看）；霞鹜文楷、得意黑、思源黑体 / 宋体（**OFL 1.1**）；MiSans、阿里巴巴普惠体（官网称免费商用）；站酷字库（每个字体授权范围不同）；`wordshub/free-font`、`dengcao/free-fonts`（合集，逐个核原授权）；Font Awesome 字体 OFL。

## 三、游戏素材专属避坑

1. **"免费下载" ≠ "可以商用"**：BBC 音效个人 / 教育免费、商用要买授权；ansimuz 的 itch 页只写 Free，CC0 标注在 OpenGameArt；Mixkit 分 Free / Restricted。
2. **逐个素材看许可**：OpenGameArt、Freesound、站酷、LottieFiles、Iconify、DiceBear 每个素材 / 每个风格许可不同；一个包里也可能混着不同许可（如 Sunny Land 的配乐）。
3. **CC BY-SA 会传染**：LPC 美术、OpenMoji、夏夏第 20 期照片，衍生作品必须同协议共享——闭源商业游戏尽量别用或换成 CC0。
4. **自报许可 ≠ 来源干净**：PixelSRPG-Forge、Tiddybub（自称 CC0，抽验 `SOURCE.md`）、来源不明的"素材合集"要核来源。
5. **代码许可不覆盖美术 / 字体 / 品牌**：MIT 代码里的参考设计、照片、logo、角色形象不一定可商用；Simple Icons 商标仍受各品牌规范约束。
6. **字体单独看**：OFL 可嵌入；"免费商用"要保留官方声明；合集里的字体逐个核原授权。
7. **AI 训练 / 生成素材另看条款**：unDraw 等明确禁止 AI 训练；生成的素材也要确认平台条款与风格来源（见 `create-game-assets`，没装按 SKILL.md「搭档 skill」一节装）。
8. **许可会变**：Animate.css 已改 Hippocratic 2.1；GSAP 收费产品要商业授权；上线前复核关键依赖。

## 四、项目里怎么留证据

- 建一个 `THIRD_PARTY_NOTICES.md` 或 `CREDITS.md`（游戏可以在制作人员名单 / 设置页"许可与致谢"里露出来），每条写：素材名、来源链接、作者、许可、用法、署名文本、是否修改。
- 素材包里的 `LICENSE.txt` / `OFL.txt` / `SOURCE.md` 原样保留在仓库。
- 示例：

```text
- Kenney UI Pack — CC0 1.0, Kenney (www.kenney.nl)
- game-icons/icons — CC BY 3.0, Lorc, Delapouite et al., https://game-icons.net
- xiaxia-motion-library（夏夏的AI灵感）— MIT License, Copyright (c) 2026 夏夏的AI灵感,
  https://github.com/xiaxia-motion/xiaxia-motion-library（使用：第 37 期 37-nav-bookmark）
- Freesound: "xxx" by <作者> — CC BY 4.0, <链接>
```

## 五、可选本地来源：xiaxia-motion-library（克隆了才用，MIT）

只有本地已克隆夏夏动效库、并且确实从中取了组件时才看这一节；用途映射和接入 API 见 [`asset-map.md`](asset-map.md) 第二节。

| 内容 | 许可 | 义务 / 注意 |
| :--- | :--- | :--- |
| 原创代码（几乎所有组件） | **MIT** | 可改、可商用、可再发布；再分发保留版权和许可文本（包内 `LICENSE.txt`） |
| 第 20 期 6 个包的建筑摄影（`20-brut-concrete`、`creative`、`facade`、`peel`、`services`、`triptych`） | **CC BY-SA 3.0 / 4.0** | 要署名 + **衍生作品同协议共享** → 闭源商业游戏尽量换图不用。照片以 **WebP data URL 内嵌在 `media.js`**，换图改对应键的 base64 值并同步 README 署名 |
| 第 20 期另外 6 个包的配图（`check`、`notice`、`poster`、`signal`、`wall-in`、`wall-out`）；第 23 期 29 张纹理；第 24 期贴图 / 配乐 / 配音 | 栏目自制（AI 配图 / 程序生成 / 离线 AI 音色） | 随原创代码 MIT 一起用；23 期包里明确"零第三方版权照片"，24 期音频零外部版权依赖 |
| `Outfit` 字体（第 23 期 6 个包、第 25 期 8 个包） | **SIL OFL 1.1** | 随产品嵌入可以；保留 `Outfit-OFL.txt`；别单独卖字体 |
| PixelFX（第 24 期像素特效） | **MIT** | 保留 `vendor/pixelfx-LICENSE.txt` 与 `vendor/pixelfx-NOTICE.md` |
| React / ReactDOM / scheduler（第 1、3~8、11、14 期旧包） | **MIT** | 保留 `vendor/react-LICENSE.txt` 等许可文本 |
| Three.js r180（第 2、12、13、14 期，20 期 7 包、21 期 9 包） | **MIT** | 保留 `vendor/three-LICENSE.txt` |
| anime.js / tween.js / TSL / dancing-notes（第 14 期部分包） | **MIT** | 保留各自 `vendor/*-LICENSE.txt` |
| 音效 | 浏览器 Web Audio 现场合成 | **不含商用背景配乐**；可参考合成思路，别把别人的旋律当自有 |

**一句话**：夏夏原创部分放心用于游戏 UI，保留 `LICENSE.txt`；第 20 期的建筑照片别直接放进闭源游戏；字体保留 OFL 文件；包内 `vendor/` 第三方库都是 MIT，许可文件一起带走。在 Godot / Unity 里只重画外观时不需要这些库，但别把它们的代码顺手拷进工程。

**别误会 25 期**：8 个离线包**本身零依赖**（纯 Canvas 2D + Web Audio），GSAP / Motion / Lenis / Rive / Spline 等只在原片里出现；自己照着去装这些库时才要核许可（GSAP 在付费 / 内购游戏里要商业授权）。
