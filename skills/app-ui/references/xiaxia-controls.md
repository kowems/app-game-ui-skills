# 夏夏动效库控件速查（xiaxia-motion-library，可选来源）

**这是可选补充，不是默认来源。** 先按场景去候选库找（[`candidates-and-licenses.md`](candidates-and-licenses.md) 第一节）；只有本地已克隆夏夏库、又确实需要它这类网页 Canvas 控件时才翻这份。

位置：默认在本仓库根目录的 `xiaxia-motion-library/`（没克隆就在仓库根目录跑 `git clone --depth 1 https://github.com/xiaxia-motion/xiaxia-motion-library xiaxia-motion-library`；也可用环境变量 `XIAXIA_LIB` 或 `--lib` 指到别处）。

- `README.md`：37 期完整目录；`catalog.json`：352 条机器目录（字段 `note`、`id`、`name`、`interaction`、`hasInteractiveSubpage`、`zip`、`sourceFile`、`notePage`、`tools`、`implementation`、`onlineSource`、`liveUrl`、`durationSeconds`）。
- 笔记：`notes/note-01.md` ~ `note-37.md`；离线包：`zips/<id>.zip`（解压双击 `index.html` 可断网看）；单文件源码：`source/<id>.js`（如 `source/37-nav-bookmark.js`）。
- **整期打包 zip**（一次拿全该期所有款，不在 catalog 里）：`32-afterglow`、`33-sliders`、`34-knobs`、`35-likes`、`36-pull-refresh`、`37-bottom-nav`。
- **zip 内部布局**：1~28 期解压后文件在根目录；29~37 期解压后是同名子目录（如 `37-nav-bookmark/effect.js`），32 期是 `32-glow-*/effect.js`。复制前先看清路径。
- 搜索：`python3 scripts/find_asset.py <关键词>`（在本 skill 目录下跑；装到 `~/.claude/skills/` 后可用 `python3 ~/.claude/skills/app-ui/scripts/find_asset.py <关键词>`），常用参数 `--note 37`、`--notes`、`--interactive`、`--json`、`--limit 0`。

## 一、可以直接挂到自己页面上的（有统一接口，首选）

| 需求 | 期号 | 数量 | 接入 API | 画布 / 要点 |
| :--- | :---: | :---: | :--- | :--- |
| 底部导航 | 37 | 10 | `XiaxiaNav.<key>.mount(canvas, { initial, compact, transparent, reducedMotion, onChange(index, item), onReselect() })` | 1440×1080；要贴底导航栏用 1440×600 + `compact: true, transparent: true`；`player.select(2)`、`player.index`、`player.name`、`player.reset()`、`player.destroy()` |
| 下拉刷新 | 36 | 10 | `XiaxiaPull.<key>.mount(canvas, { onRefresh({index, signal}), onState, onError, onComplete })` | 4:3 推荐；`onRefresh` 可返回 Promise，可被 `signal` 取消；进度 ≥ 0.79 触发；`player.pull/release/cancel/refresh/reset/deactivate/activate/destroy` |
| 点赞 | 35 | 10 | `XiaxiaLikes.<key>.mount(canvas, { onState, onChange(value), onComplete(value) })` | 4:3；`button.value/state`、`button.tap()/press()/release()/reset()/destroy()`；不联网，只做展示 |
| 旋钮 | 34 | 10 | `XiaxiaKnobs.<key>.mount(canvas, { value, onInput(v), onChange(v) })` | 4:3；`value` 为 0~1；`knob.value` 读写；`knob.destroy()` |
| 滑块 | 33 | 10 | `XiaxiaSliders.<key>.mount(canvas, { value, onInput(v), onChange(v) })` | 1200×900；`value` 0~1；双头用 `XiaxiaSliders.range`，传 `[0.2, 0.8]`；`slider.value`、`slider.description`、`slider.destroy()` |
| 加载动画 | 30 | 10 | `drawLoading(canvas, position, options)` | 4:3；`position` 0~1，最后 1/4 是完成动作；`{ labels: false, transparent: true }` 只画控件；**全局函数**，同页多款要 iframe 或改名 |
| 时钟 | 31 | 10 | `drawClock(canvas, position, options)` | 4:3；`position` 0~1；`{ labels: false, transparent: true }`；读数随动画变，不读系统时间；全局函数同样注意冲突 |
| 浮光 UI | 32 | 16 | Web Components：`<ag-stage palette="rose"><ag-picker ...></ag-picker></ag-stage>` + 引入 `effect.js`；整套 `afterglow.js` 在 `zips/32-afterglow.zip` | 每款 `effect.js` 自带元素、样式和渲染；无 WebGL 时回落 CSS 渐变；`ag-stage` 控制光色 / 亮度 / 触音 |

**`<key>` 款名（按包 id 后缀）**

- 37 底部导航：`label` 伸缩标签、`island` 浮岛让位、`spring` 弹线落点、`lens` 磨砂透镜、`flip` 翻面选中、`orbit` 环轨居中、`bookmark` 抽屉书签、`spotlight` 聚光追踪、`split` 双岛开合、`ink` 墨滴相连
- 36 下拉刷新：`jelly` 果冻拉环、`duck` 小鸭冲浪、`cat` 猫咪钓鱼、`lamp` 拉绳开灯、`capsule` 扭蛋掉落、`coffee` 咖啡萃取、`rocket` 弹弓火箭、`rainbow` 雨后彩虹、`vinyl` 黑胶打碟、`frog` 青蛙吃币
- 35 点赞：`jelly` 果冻爆赞、`pixel` 像素暴击、`paw` 猫爪盖章、`neon` 霓虹通电、`flip` 翻牌破万、`water` 水滴灌心、`spring` 弹簧拇指、`arrow` 一箭穿心、`beads` 磁珠聚心、`hold` 长按连赞
- 34 旋钮：`detent` 磁吸换挡、`jelly` 果冻回弹、`aperture` 光圈收放、`gear` 齿轮卡位、`capsule` 扭蛋机、`temperature` 冷暖调温、`amplifier` 复古音响、`flywheel` 惯性飞轮、`vinyl` 黑胶搓盘、`windup` 发条上弦
- 33 滑块：`wave` 音浪滑块、`elastic` 橡皮筋、`lens` 玻璃刻度、`mood` 心情滑块、`snap` 磁吸档位、`temperature` 水滴调温、`daylight` 日夜调光、`blocks` 积木撞击、`range` 双头滑块、`gravity` 重力滑块
- 30 加载：`dots` 弹跳三点、`ring` 流光圆环、`jelly` 果冻吞球、`tape` 磁带缓冲、`flip` 机械翻页、`water` 水滴注满、`blocks` 积木拼合、`radar` 雷达扫描、`petals` 花瓣绽放、`rocket` 火箭发射
- 31 时钟：`bounce` 弹跳秒针、`flip` 机械翻页、`sunrise` 日出时钟、`orbit` 星轨时钟、`nixie` 辉光管钟、`matrix` 点阵时钟、`hourglass` 翻转沙漏、`watch` 机械腕表、`cuckoo` 布谷鸟钟、`alarm` 撞色闹钟
- 32 浮光（元素名）：`ag-picker` 地区选择、`ag-slider` 亮度滑杆、`ag-switches` 双行开关、`ag-player` 光丝播放器、`ag-motifs` 图案切换、`ag-calendar` 月历、`ag-segment` 比例选择、`ag-export` 壁纸导出、`ag-heart` 喜欢、`ag-input` 文字输入、`ag-checklist` 待办清单、`ag-progress` 进度条、`ag-timer` 环形计时器、`ag-stepper` 数字步进器、`ag-clock` 世界时钟、`ag-select` 下拉选择

**接入模板（底部导航，其余同理，以包内 README 为准）**

```html
<canvas id="nav" width="1440" height="600"
        style="display:block;width:min(100%,620px);height:auto"></canvas>
<script src="./effect.js"></script>
<script>
  const effect = window.XiaxiaNav.bookmark;
  const player = effect.mount(document.getElementById('nav'), {
    initial: 0, compact: true, transparent: true,
    onChange(index, item) { /* 切换你自己的页面 */ },
    onReselect() { window.scrollTo(0, 0); }
  });
  // 卸载：player.destroy();
</script>
```

**接入模板（加载动画）**

```html
<canvas id="demo" width="960" height="720" style="width:100%"></canvas>
<script src="./effect.js"></script>
<script>
  const canvas = document.querySelector("#demo");
  (function frame(ms) {
    drawLoading(canvas, (ms % 1875) / 1875, { labels: false, transparent: true });
    requestAnimationFrame(frame);
  })(0);
</script>
```

## 二、整包接入（没有统一 mount 接口，包内 README / viewer.js 为准）

| 需求 | 期号 | 数量 | 款名 / 说明 |
| :--- | :---: | :---: | :--- |
| 开关 | 26 | 10 | `apple` 极简苹果、`jelly` 果冻弹跳、`sky` 昼夜穹顶、`glass` 液态玻璃、`metal` 金属拨杆、`lamp` 拉绳台灯、`brutal` 粗野积木、`pixel` 像素掌机、`flap` 机械翻牌、`cyber` 全息赛博；Canvas 2D，约 17 KB/包 |
| 进度条 | 27 | 10 | `liquid` 液态玻璃管、`fuse` 引信爆燃、`zipper` 金属拉链、`ink` 宣纸水墨、`lego` 乐高像素积木、`laser` 激光灼刻、`flap` 多米诺翻牌、`magma` 熔岩能量舱、`jelly` 果冻糖霜、`cyber` 全息霓虹过载；约 15–16 KB/包 |
| 音量 | 28 | 10 | `subwoofer` 振膜低音炮、`braun` 博朗静音键、`spectrum` 频谱声柱墙、`brutal` 粗野爆音筒、`string` 拨弦声波轨、`glass` 玻璃声波杯、`dbmeter` 复古分贝针表、`louvers` 建筑百叶调音板、`fader` 电动控台推子、`fork` 建筑音叉共鸣箱；约 16–17 KB/包 |
| 按钮 | 29 | 10 | `plane` 弥散纸飞机、`dodge` 傲娇躲猫猫、`glass` 液态玻璃、`shred` 碎纸机删除、`mercury` 水银分身、`balloon` 气球连击、`daynight` 一键昼夜、`slam` 重力回弹、`magnet` 弹力磁吸、`blackhole` 黑洞吞噬 |
| 键盘 | 22 | 5 | `typewriter` 高定复古打字机、`cat` 小猫陪打字、`garden` 字母花园、`melody` 旋律键盘、`laser` 激光输入框 |
| 卡片 | 23 | 6 | `arc` 弧形焦点画廊、`ring` 环形滑廊、`spotlight` 聚光人像轮播、`swap` 堆叠换卡、`pricing` 液态玻璃定价卡、`tech` 科技悬停卡 |

这些包是一套完整页面：`effect.js` 负责绘制（会导出各自函数，如 26 期 `window.SwitchEffect`、29 期 `window.drawButton`），`viewer.js` 管交互、演示切换和键盘触摸，`sound.js` 是 Web Audio 合成短音（默认关闭）。接入时二选一：

1. 整包当 iframe / 页面嵌入（最省事，样式事件天然隔离）；
2. 复制整包进项目，照包内 `README.md` 改 `viewer.js` 里的回调或把绘制函数接到自己的状态上（改前先读 `effect.js` 顶部注释和 `README.md`「修改方式」）。

## 三、整期控件模板（演示 + 可操作入口，适合抄交互和样式）

| 期号 | 风格 | 数量 | 覆盖的控件 |
| :---: | :--- | :---: | :--- |
| 16 | 几何风 | 15 | 导航栏、选中列表、横拖卡片、翻页指示器、播放器、曲线图/折线图、计时盘、字轮计数器、多行输入、配色下拉、深色开关、线宽滑块、按钮、进度条 |
| 17 | 冰蓝拟物 | 16 | 按钮、环形加载、唱片播放器、音量滑杆、拨动开关、分段选择、搜索框、趋势曲线、日期选择器、下拉菜单、复选框、单选按钮、确认弹窗、分段进度、强度旋钮、保存提示 toast |
| 18 | 黑白极简 | 14 | 按钮、加载、波形播放器、双端范围滑块、同步开关、下划线导航、命令搜索、搜索结果、趋势图、日期带、模式菜单、复选/单选面板、对话框、细线进度 |
| 19 | 新拟物 | 14 | 按钮、加载、波形音频控制台、270° 音量旋钮、电源开关、三段模式键、内凹搜索、结果选中、趋势图、滚轮日期、凹面菜单、复选/单选、确认对话框、圆环进度 |
| 20 | 新粗野主义 | 37（13 组可操作） | 教学片式画面；可操作的 13 组：`20-brut-button` 按钮、`chart` 柱图、`check` 勾选、`data` 数位滚动、`list` 结果列表、`notice` 票根提示、`progress` 进度、`radio` 单选、`search` 搜索、`select` 下拉、`slider` 滑杆、`switch` 开关、`tabs` 切换 |
| 21 | 弥散光 | 9 | `21-diffuse-dial` 阻尼刻度、`charge` 蓄力发送、`player` 波形播放器、`pass` 全息通行证、`dock` 光标导航、`code` 验证码、`notices` 通知堆叠、`sync` 同步光环、`like` 心动反馈 |

各期文件布局不一样，接之前先看清：

- **16~19 期**：每包都带 `index.html`（演示）+ `interactive/index.html`（可操作入口），交互逻辑在 **`interactive/controls.js`**；另有 `player.js`（时间线播放，`window.singleEffect.seek(秒)` / `play()` / `pause()`）、`settings.js`。
- **20 期**：没有 `interactive/` 目录；37 组里 13 组可操作，交互直接写在 `index.html` / `player.js` 里。7 组带 `vendor/three.js`，12 组带 `media.js`（图片以 WebP data URL 内嵌）。
- **21 期**：顶层 `controls.js` + `viewer.js`，每包都带 `vendor/three.js`（做金属侧边和光球）。
- **10~15 期**：`player.js` + `settings.js` 播时间线，当风格 / 教学参考。

**都没有统一 `mount` 接口**：可整包 iframe 嵌入，或复制 `effect.js` 后照对应的 `controls.js` / `viewer.js` / `index.html` 接自己的事件（20 期这类播放器包按包内 README 用 `NeoEffect.ready()` → `NeoEffect.draw(ctx, 原片秒数)`，也可 `window.singleEffect.seek()/play()/pause()`）。

## 四、风格与视觉参考（没有现成交互接口，拿来学 / 当素材）

- **第 10 期 拟物材质**（11 组）：拉丝铝旋盘、冰蓝开关、曜石调频、键帽计算器、木纹皮革电台、多材质开关、双面板聚合/切分、柔白音量旋钮等。
- **第 11 期 12 种设计风格**（15 组）：包豪斯、新粗野、黏土、赛博朋克、杂志编辑、玻璃拟态、黑白极简、新拟物、像素、手绘涂鸦、瑞士平面、Y2K（主图微晃 + 作品墙）。
- **第 15 期 复古橡皮管**（13 组）：收藏计数、音量推子、灯泡开关、放映机、下拉刷新、搜索键、验票章、星级评分、戏票回弹、打字机等。
- **第 24 期 像素打斗**（1 组）：纯代码实时像素渲染引擎（384×288 缓冲、60fps、三舞台、七招式、16-bit 街机 HUD、PixelFX MIT 特效、离线 AI 配音）。
- **第 25 期 8 款前端动效工具**（8 组）：Motion、Lenis、GSAP ScrollTrigger、Rive、Spline、Paper Shaders、NumberFlow、Sonner + Vaul 的交互示范；附中文 AI 速查提示词。**离线包本身零依赖**（纯 Canvas 2D + Web Audio，不含这些库）；只有照着示范自己去装 GSAP 等库时，才要按各自许可核一遍（GSAP 在付费 / 内购产品里要商业授权）。
- **第 1~9 期**：卡片、番茄钟、健身打卡、标签展开、滑杆、消息通知、多光标等交互动效参考（01、03~08 可交互）。
- **第 12~14 期**：粒子、蒲公英烟花、粒子变形、AI 编程工具展示动效参考。

## 五、接入注意事项

- 每个包里的 `LICENSE.txt` 要保留；原代码 MIT。
- **包内 `vendor/` 的第三方运行库各自 MIT，许可文件要一起保留**：React / ReactDOM / scheduler（第 1、3~8、11、14 期等旧包）；Three.js r180（第 2、12、13、14、20、21 期部分包，`vendor/three-LICENSE.txt`）；anime.js / tween.js / dancing-notes / tsl（第 14 期部分包）；PixelFX（第 24 期，另附 `pixelfx-NOTICE.md`）。
- 声音：`sound.js` 是浏览器 Web Audio 现场合成短音，默认静音；**不含商用背景配乐**（24 期的配乐与配音也是代码生成 / 离线 AI 音色，零外部版权依赖）。
- 字体：第 23、25 期包内 `Outfit-Bold.ttf` 是 OFL 1.1（附 `Outfit-OFL.txt`），不要删。
- 第 20 期 6 个包带 CC BY-SA 建筑摄影（`20-brut-concrete`、`creative`、`facade`、`peel`、`services`、`triptych`）；商用闭源产品尽量避开或替换图片。**这些照片不是独立图片文件，而是以 WebP data URL 内嵌在 `media.js` 里**：换图要替换 `media.js` 中对应键的 `data:image/webp;base64` 值，并同步更新包内 README 的摄影署名。20 期另外 6 个带 `media.js` 的包（`check`、`notice`、`poster`、`signal`、`wall-in`、`wall-out`）用的是栏目自制 AI 配图，可随原创代码一起用。
- `prefers-reduced-motion`：**全库都读系统的减少动态效果偏好**——播放器包（10~21 期等）在 reduce 时默认从暂停开始，交互组件（22~37 期）会减弱或关掉动画，01/03~08 的交互入口也传 `reducedMotion`。但"跟随系统"不等于你的产品有开关：项目里仍要给用户一个"减弱动态效果"选项，并自己检查装饰动效。
- 同一页放多个同期的滑块 / 旋钮 / 导航等没问题（各自 `mount` 不同 canvas）；`drawLoading` / `drawClock` 是全局函数且各自改名麻烦 → 放 iframe 隔离最稳。
- 每个 zip 都带 `提示词.txt`：想改配色或交互，可以把解压目录 + 提示词一起给 AI 在已验证的源码上改。
