# APP 方向：素材来源与商用许可速查

依据：各库官方仓库 / 官网原文（核对日期 2026-12-26）。许可会变，上线前如时间已久请复核原仓库。

**默认从下面的候选库找素材**（第一、二节）；本地若已克隆夏夏动效库，它的许可在第五节（可选来源）。

## 一、按场景选库（默认先看这里）

⚠️ 这些库**未随本仓库附带代码或素材**：挑中哪个 → 去它的官方仓库 / 官网下载，按对应许可和注意事项引入项目；拿不准就别用，别用来路不明的搬运副本。

| 要做什么 / 什么技术栈 | 先看这些库 | 许可速查 |
| :--- | :--- | :--- |
| 原生 HTML/CSS/JS、小程序 web-view 的小控件 / 加载 / 悬停特效 | Uiverse Galaxy；SpinKit、Loaders.css、css-loaders、Epic Spinners、Magic | 全 MIT（见下「动效 / UI 组件」） |
| React + Tailwind / shadcn 项目的现成组件 | Magic UI、Animata、Cult UI、Origin UI、HyperUI；React Bits、Animate UI；中文可看 LeiBox | MIT；后三个（React Bits、Animate UI、LeiBox）是 MIT + Commons Clause |
| 营销页 / 后台 / 电商静态页面 | HyperUI（Tailwind）；Float UI（先看自定义许可） | MIT / 自定义许可 |
| 复古系统风：Win98 / XP / 7 / 红白机 / 老 Mac | 98.css、XP.css、7.css、NES.css、system.css | 全 MIT；React95 的 MIT 不含微软 Windows 图片 |
| 页面 / 列表过渡、滚动动效 | Motion（原 Framer Motion）、AutoAnimate | MIT |
| 通用图标 | Lucide（ISC）、Tabler、Phosphor、Heroicons、Bootstrap Icons、Iconoir（MIT）、Material Icons（Apache 2.0）、Simple Icons（CC0）、Iconify（混许可） | 见下「图标」表 |
| 品牌 / 品牌 logo | Simple Icons | CC0，但商标仍受各品牌规范约束 |
| 插画 / 空状态 / 头像 / 表情 / 照片 | unDraw；Open Doodles / Open Peeps / Humaaans；DiceBear、Boring Avatars；Fluent Emoji、Noto Emoji、Twemoji、OpenMoji；Pexels / Unsplash | 逐个看（多数 CC0 / MIT / 免费商用，注意 unDraw、DiceBear 风格、OpenMoji 的限制） |
| 中文字体 / 西文字体 | Google Fonts、Fontsource；霞鹜文楷、得意黑、思源黑体 / 宋体；MiSans、阿里巴巴普惠体、站酷字库 | OFL 1.1 / 官网免费商用（逐个看） |
| 品牌设计规范（配色、字号、组件范式） | `design-md` skill（84 套品牌 DESIGN.md，装了就用；没装取 VoltAgent/awesome-design-md 里的同名文件） | 只作设计参考，不复制品牌素材 |
| 免费 Lottie 动画 | LottieFiles（播放器 lottie-web 开源） | 每个动画看作者设置 |
| 想按免费游戏/UI 素材导航找别的 | gresource（中文索引）；awesome 列表类 | 索引本身 CC0，素材逐个看 |
| 网页 Canvas 控件（底部导航、下拉刷新、点赞、旋钮、滑块…） | 本地已克隆的夏夏动效库（**可选**，见第五节与 [`xiaxia-controls.md`](xiaxia-controls.md)） | MIT，个别第三方素材另看 |

## 二、各库许可速查

### 动效 / UI 组件

| 名称 | 许可 | 注意 |
| :--- | :--- | :--- |
| Magic UI、Animata、Uiverse Galaxy、Cult UI、Origin UI、HyperUI | **MIT** ✅ | 可商用，保留许可文本 |
| React Bits、Animate UI、LeiBox | **MIT + Commons Clause** | 可放进产品商用；**不能单独卖 / 再分发组件本身**；LeiBox 部分组件复现公开设计，逐组件看来源 |
| Float UI | 自定义许可 | 可做无限产品、可卖终端产品；**不能单独分发组件**，不能做成"让用户自己搭产品"的组件器 |
| Motion（原 Framer Motion）、AutoAnimate | **MIT** ✅ | 主流动画库 |
| 复古系统 UI CSS：98.css、XP.css、7.css、NES.css、system.css | **MIT** ✅ | 怀旧 Win98 / XP / Win7 / 红白机 / 老 Mac；React95 的 MIT **不含微软 Windows 图片**，别用它的系统图标位图 |
| SpinKit、Loaders.css、css-loaders、Epic Spinners、Magic | **MIT** ✅ | 纯 CSS / SVG 加载动画，体积小 |
| MotionShelf、frontend-interaction-lab、js-effects | 未写 / 待核 | 只当参考，别直接搬；要用先核许可 |
| ⚠️ Animate.css | **Hippocratic License 2.1**（已不是 MIT） | 带人权等使用限制；商业项目不想折腾就别用 |
| ⚠️ Hover.css | 个人 / 开源免费，**商用要买商业授权** | 商用前确认 |
| ⚠️ GSAP | "No Charge" 免费许可 | 终端用户不为产品付任何费用才免费；**付费 APP / 内购游戏要买 Business 授权**（客户一次性付你开发费没问题） |

### 图标 / 头像 / 表情 / 插画

| 名称 | 许可 | 注意 |
| :--- | :--- | :--- |
| Phosphor Icons、Heroicons、Bootstrap Icons、Iconoir、Tabler Icons | **MIT** ✅ | 可商用 |
| Lucide | **ISC** ✅ | 可商用 |
| Material Design Icons（Google） | **Apache 2.0** ✅ | 保留许可 / NOTICE |
| Simple Icons（3400+ 品牌 logo） | **CC0** | 商标本身仍受各品牌规范约束，别暗示合作 |
| Font Awesome Free | 图标 **CC BY 4.0（要署名）** / 字体 OFL 1.1 / 代码 MIT | 免费版要署名 |
| Remix Icon | 自定义「Remix Icon License v1.0」 | 可商用、可改、可随产品分发、署名可选；**不能单独卖图标包** |
| Fluent Emoji | **MIT** ✅ | 微软开源 emoji |
| Noto Emoji | 字体 OFL 1.1；工具和多数图片 Apache 2.0 | 保留许可 |
| Twemoji | 图形 **CC BY 4.0（要署名）** / 代码 MIT | 署名 |
| OpenMoji | **CC BY-SA 4.0** | 署名 + 衍生同协议共享 |
| Iconify icon-sets | 各图标集许可不同 | 逐个看，部分要署名 |
| DiceBear | 代码 MIT；**每个头像风格许可不同** | 用前看对应风格（CC0 / CC BY 4.0 等） |
| Boring Avatars | **MIT** ✅ | 字符串生成 SVG 头像 |
| unDraw | 免费商用、免署名 | **禁止**：AI 训练、复刻 unDraw、打包转卖 / 再分发插画 |
| Open Doodles / Open Peeps / Humaaans | **CC0** ✅ | 免署名 |
| Pexels / Unsplash | 免费商用、不强制署名 | 不能原样转卖、不能拼同类图库；Pexels 不得丑化可识别人物 |

### 字体

| 名称 | 许可 | 注意 |
| :--- | :--- | :--- |
| Google Fonts、Fontsource | 每个字体自带许可（多为 OFL / Apache）；Fontsource 工具 MIT | 逐个看字体目录 |
| 霞鹜文楷、得意黑 Smiley Sans、思源黑体 / 宋体 | **OFL 1.1** ✅ | 保留许可文件 |
| MiSans（小米） | 官网称全球免费商用 | 保留官方声明；上线前再看官网当前条款 |
| 阿里巴巴普惠体 | 官网称永久免费正版商用 | 同上 |
| 站酷字库 | 有免费商用专区，**每个字体授权范围不同** | 逐个看授权范围 |
| `wordshub/free-font`、`dengcao/free-fonts` | 合集，README 称都附免费商用授权出处 | 收录 / 使用前仍逐个核对原字体授权 |

### 索引 / 其他

- gresource（中文游戏素材索引，CC0-1.0）、awesome 列表类（列表本身许可另看）、LottieFiles（每个动画许可看作者设置，lottie-web 开源）。
- 游戏向候选（2D / 3D / 音效等）不在本 skill 范围，见 game-ui skill 的许可速查（一起装时可用）。

## 三、许可避坑（贴在脑门上）

1. **MIT + Commons Clause ≠ MIT**：能放进产品商用，不能单独卖 / 再分发组件本身。
2. **CC BY = 要署名**；**CC BY-SA = 要署名 + 衍生作品同协议共享**（闭源商用慎用）；**CC BY-NC = 不能商用**（Freesound 里常见）。
3. **"免费下载" ≠ "可以商用"**：逐素材 / 逐字体 / 逐风格看具体那一条。
4. **代码开源不代表里面的照片、插画、字体、品牌 logo、参考设计有商用授权**。
5. **自报许可 ≠ 来源干净**：来源不明的合集先核来源再用。
6. **许可会变**：Animate.css 已改 Hippocratic 2.1；上线前复核关键依赖。

## 四、项目里怎么留证据

- 建一个 `THIRD_PARTY_NOTICES.md`（或 `CREDITS.md`），每条写：素材名、来源链接、作者、许可、用法、署名文本、是否修改。
- 随包保留 `LICENSE.txt` / `OFL.txt` / `NOTICE` 等原始文件。
- 示例：

```text
- Magic UI — MIT License, <链接>（使用：marquee 跑马灯组件）
- <素材名> — CC BY 4.0，作者 <名字>，<链接>
- xiaxia-motion-library（夏夏的AI灵感）— MIT License
  Copyright (c) 2026 夏夏的AI灵感
  https://github.com/xiaxia-motion/xiaxia-motion-library
  使用：第 37 期 37-nav-bookmark（抽屉书签）
```

## 五、可选本地来源：xiaxia-motion-library（克隆了才用，MIT）

只有本地已克隆夏夏动效库、并且确实从中取了组件时才看这一节；控件清单和接入 API 见 [`xiaxia-controls.md`](xiaxia-controls.md)。

| 内容 | 许可 | 义务 / 注意 |
| :--- | :--- | :--- |
| 原创代码（几乎所有组件） | **MIT** | 可改、可商用、可再发布；再分发保留版权与许可文本（包内 `LICENSE.txt`） |
| 第 20 期 6 个包的建筑摄影（`20-brut-concrete`、`creative`、`facade`、`peel`、`services`、`triptych`） | **CC BY-SA 3.0 / 4.0** | 要署名原作者；**衍生作品必须按相同协议共享** → 闭源商业产品尽量换图不用。照片以 **WebP data URL 内嵌在 `media.js`**，换图改对应键的 base64 值并同步 README 署名 |
| 第 20 期另外 6 个包的配图（`check`、`notice`、`poster`、`signal`、`wall-in`、`wall-out`）；第 23 期 29 张纹理 | 栏目自制（AI 配图 / 程序生成） | 随原创代码 MIT 一起用；23 期纹理是程序生成的抽象图，包里明确"零第三方版权照片" |
| `Outfit` 字体（第 23 期 6 个包、第 25 期 8 个包） | **SIL OFL 1.1** | 可随产品嵌入；保留 `Outfit-OFL.txt`；不要单独卖字体 |
| PixelFX（第 24 期像素特效） | **MIT** | 保留 `vendor/pixelfx-LICENSE.txt` 与 `vendor/pixelfx-NOTICE.md` |
| React / ReactDOM / scheduler（第 1、3~8、11、14 期旧包） | **MIT** | 保留 `vendor/react-LICENSE.txt` 等许可文本 |
| Three.js r180（第 2、12、13、14 期，20 期 7 包、21 期 9 包） | **MIT** | 保留 `vendor/three-LICENSE.txt` |
| anime.js / tween.js / TSL / dancing-notes（第 14 期部分包） | **MIT** | 保留各自 `vendor/*-LICENSE.txt` |
| 音效 | 浏览器 Web Audio 现场合成 | 不含商用背景配乐；合成思路可参考，别把别人的旋律当自有。24 期配乐与配音是代码生成 / 离线 AI 音色，零外部版权依赖 |

**一句话**：夏夏原创部分放心用，保留 `LICENSE.txt`；**第 20 期那 6 个包的建筑照片别直接放进闭源产品**；字体保留 OFL 文件；包内 `vendor/` 的第三方库都是 MIT，把它们的许可文件一起带走。

**别误会 25 期**：那 8 个离线包**本身零依赖**（纯 Canvas 2D + Web Audio），GSAP / Motion / Lenis / Rive / Spline / Lottie 等只出现在原片里。只有你照着示范自己去装这些库，才要按各自许可核一遍（GSAP 在付费 / 内购产品里要商业授权）。
