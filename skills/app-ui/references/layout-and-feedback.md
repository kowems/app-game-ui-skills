# APP UI 规则与自检清单

适用：手机 App、H5 / 网页应用、小程序、后台页面。目标是**能读、能点、能返回、状态齐全、无障碍**，最后才是好看。

## 1. 页面骨架

- 一屏只放一个主动作；次要动作放文字链 / 更多菜单；一屏最多 1~2 个强动效。
- 顶部：状态栏安全区 + 标题（可带返回、右操作）；底部：底部导航（3~5 项）或主按钮。
- 长内容用自然滚动，**不要给页面写死 `height: 100vh`**（手机地址栏/键盘会顶坏）；用 `min-height: 100dvh`（老浏览器退回 `100vh`）。
- 底部导航 3~5 项，每项图标 + 短文字，当前项要一眼能看出（填充、颜色、底线至少两样）；不要和分段 Tab 叠在一起让人分不清层级。
- 表单：label 放在输入框上方或明确关联；输入类型用对（`type="tel/email/number"`、`inputmode`、`autocomplete`、`enterkeyhint`）；提交按钮不能被键盘顶出视口。控件怎么选（浮动标签、验证码方格、拖拽上传、日期范围、滑块、自动补全、级联、标签输入、密码框、下拉 vs 单选、校验报错、帮助文字、必填星号）和每个的一句提示词见 [`forms.md`](forms.md)。

```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
```

```css
:root {
  --safe-top: env(safe-area-inset-top, 0px);
  --safe-bottom: env(safe-area-inset-bottom, 0px);
}
.app-bar { padding-top: calc(12px + var(--safe-top)); }
.bottom-nav { padding-bottom: max(8px, var(--safe-bottom)); }
.toast { bottom: calc(16px + var(--safe-bottom)); }
```

### 设置页排版（三条规则 + 一个例外）

设置页是"开关 / 选一下、改完马上生效"的小选项集合；它和顺序填写的表单排法不一样，别混。

1. **一项设置占一行，名称放左边、控件放右边**：左边找名称，右边看选项；开关 / 勾选框靠右对齐，别让每行控件左右乱跳。整行可点更好（触屏整行 ≥ 44px 高）；名称用 `<label for>` 和控件关联。
2. **去掉最外面那层框**：页面本身就是一层底，不要再给整页套一张大卡片（卡片里再套卡片更糟）；分块靠分组标题和留白，不靠一层层边框。
3. **分组要清楚**：每个组加组标题；**组间留白明显大于组内**（例：组内 8~12px、组间 24~32px）；**删除、清空、退出登录等破坏性操作单独放最后一组**，别挨着普通开关，按钮写清动作。
4. **例外——顺序填写的表单改上下排**：注册、收货地址、改密码这类要用户按顺序填的表单，左右排会把输入框和错误提示挤在半列里 → **名称放上面、输入框占满整行**，错误提示也有整行位置。

**一句话选法：小控件、改完即生效的设置 → 左右排；要按顺序填的表单 → 上下排。**

## 2. 触控与手势

- 可点区域：iOS ≥ 44×44pt，Android ≥ 48×48dp，网页建议 ≥ 48×48px；相邻按钮间距 ≥ 8px。
- 主要操作放屏幕下半部拇指够得着的地方；破坏性操作（删除、清空）别和主按钮贴太近。
- 不要只靠 hover 才有信息（手机没有 hover）；滑动/长按等手势必须另有可见按钮或菜单可替代。
- 不劫持页面滚动；横向滑动手势要给明确提示，别和返回手势冲突。
- 禁用状态要说明原因（如"满 99 元包邮"），不要只是灰掉。

### 桌面端悬停子菜单：预测锥（安全三角）

只有桌面端（鼠标 / 触控笔）的多级悬停菜单用得上：鼠标从一级菜单**斜着**移向子菜单时，会先经过中间的别的菜单项，普通写法会让子菜单立刻关掉，或者半路切到别的菜单项。**预测锥**就是给"赶路"这段画一条安全通道：鼠标还在通往子菜单的三角形里，就不让沿途菜单项抢走。

1. **开锥**：子菜单打开时，拿鼠标当时的位置当顶点，再取子菜单离鼠标最近那条边的两个角，三点连成一个三角形。
2. **锥内**：鼠标在三角形里 = 正朝子菜单走 → 保持当前子菜单打开，忽略沿途菜单项的悬停切换（也压住触发项"移出就关"）。
3. **出锥**：移出三角形 → 立即按普通悬停切换；在锥内停住不动 300ms → 也交还给普通悬停；进到子菜单里 → 保持打开，锥结束。

只对鼠标 / 触控笔生效（`pointerType === 'mouse' | 'pen'`）；**触屏、键盘、点击、Esc、焦点逻辑一行都不改**。

```js
// 预测锥（安全三角）：只对鼠标 / 触控笔生效；触屏、键盘、点击照旧
const isMouseLike = (e) => e.pointerType === 'mouse' || e.pointerType === 'pen';

function pointInTriangle(px, py, a, b, c) {
  const sign = (p1, p2, p3) =>
    (p1.x - p3.x) * (p2.y - p3.y) - (p2.x - p3.x) * (p1.y - p3.y);
  const p = { x: px, y: py };
  const d1 = sign(p, a, b), d2 = sign(p, b, c), d3 = sign(p, c, a);
  return !((d1 < 0 || d2 < 0 || d3 < 0) && (d1 > 0 || d2 > 0 || d3 > 0));
}

// 取子菜单朝向鼠标那条边的两个角；鼠标已在子菜单里 → null（不需要锥）
function nearCorners(rect, p) {
  const edges = [];
  if (p.x < rect.left) edges.push([rect.left - p.x, [{ x: rect.left, y: rect.top }, { x: rect.left, y: rect.bottom }]]);
  if (p.x > rect.right) edges.push([p.x - rect.right, [{ x: rect.right, y: rect.top }, { x: rect.right, y: rect.bottom }]]);
  if (p.y < rect.top) edges.push([rect.top - p.y, [{ x: rect.left, y: rect.top }, { x: rect.right, y: rect.top }]]);
  if (p.y > rect.bottom) edges.push([p.y - rect.bottom, [{ x: rect.left, y: rect.bottom }, { x: rect.right, y: rect.bottom }]]);
  if (!edges.length) return null;
  edges.sort((u, v) => u[0] - v[0]);
  return edges[0][1];
}

// 子菜单打开时调用；apex = 鼠标离开触发项时的位置
// onDone(reason, point)：'submenu' 进子菜单 | 'leave' 出锥 | 'dwell' 锥内停住满 dwellMs
function startSafeTriangle({ apex, submenu, dwellMs = 300, onDone }) {
  const rect = submenu.getBoundingClientRect();
  const corners = nearCorners(rect, apex);
  if (!corners) return { stop() {} };

  let timer = 0;
  let finished = false;
  const cleanup = () => {
    clearTimeout(timer);
    window.removeEventListener('pointermove', move, true);
    window.removeEventListener('pointerout', out, true);
  };
  const finish = (reason, point) => {
    if (finished) return;
    finished = true;
    cleanup();
    onDone(reason, point);
  };
  const move = (e) => {
    if (!isMouseLike(e)) return;
    const point = { x: e.clientX, y: e.clientY };
    const inSubmenu = point.x >= rect.left && point.x <= rect.right &&
                      point.y >= rect.top && point.y <= rect.bottom;
    if (inSubmenu) return finish('submenu', point);
    if (!pointInTriangle(point.x, point.y, apex, corners[0], corners[1])) {
      return finish('leave', point);
    }
    clearTimeout(timer); // 还在锥内：鼠标停满 dwellMs 才交还普通悬停
    timer = setTimeout(() => finish('dwell', point), dwellMs);
  };
  const out = (e) => {
    if (isMouseLike(e) && !e.relatedTarget) finish('leave', { x: e.clientX, y: e.clientY });
  };
  window.addEventListener('pointermove', move, true);
  window.addEventListener('pointerout', out, true);
  return {
    stop() {
      if (finished) return;
      finished = true;
      cleanup();
    },
  };
}
```

接法：

- 触发项悬停打开子菜单时调 `startSafeTriangle`，返回值存成 `cone`；其他菜单项的悬停切换开头加一句 `if (cone) return;`，触发项"移出就关"的逻辑在 `cone` 存在时也先别执行。
- `onDone` 里先把 `cone = null`：`'submenu'` 不用做事；`'leave'` / `'dwell'` 用 `document.elementFromPoint(point.x, point.y)` 找鼠标下的菜单项立即切过去，找不到就按原逻辑关闭（鼠标可能停在某个菜单项上但没再触发 `pointerenter`，所以不能只等事件）。
- 关菜单、点击、按 Esc、切键盘 / 触屏时调 `cone.stop()`；每级子菜单各管各的锥。
- **顶点别跟着鼠标跑**：用鼠标离开触发项（或子菜单打开）那一刻的位置；每次移动都更新顶点，三角形会变形，鼠标会"永远在锥里"。
- 子菜单在左 / 上同样成立（`nearCorners` 按离鼠标最近的边取角）；触发项和子菜单之间有缝，就把缝隙算进锥里或加透明"桥"。
- **三角形用的是子菜单打开那一刻的位置**（`rect` 只取一次）：子菜单后来被滚动、翻转方向（左↔右、上↔下）、内容变高变宽、窗口 resize 挪了位，旧三角形就指错地方 → 这些情况先 `cone.stop()`，再按新位置重新开锥；页面滚动时最省事的做法是直接收锥。
- 手感：`dwellMs` 300ms 起步（150~300ms 之间调），太长会觉得"点了没反应"；子菜单延迟打开时，顶点取鼠标离开触发项那一刻，不是延迟结束那一刻。
- 现成轮子：项目已经在用 Floating UI 时，直接用 `safePolygon`（`useHover` 的 `handleClose`，MIT，同一套安全三角思路），不用自己写。交互设计里这叫「安全三角（safe triangle）」，macOS 的级联菜单也是类似做法；本条目来自抖音 @费纸张 的「预测锥」提示词（2026-12-26）。

## 3. 字体、颜色、间距

- 字号：移动端正文 15~17px，辅助文字 ≥ 12~13px；桌面正文 14~16px；标题层级 ≤ 3 级。行高 1.4~1.6；桌面长文每行 65~75 字符。
- 对比度：正文 ≥ 4.5:1；大字（≥ 24px 常规 / 19px 粗体）和图形、输入框边框、焦点框 ≥ 3:1。深浅色模式各自核一遍。
- 颜色要有语义 token（`--bg`、`--surface`、`--text`、`--text-muted`、`--primary`、`--danger`…），别在组件里硬写色值；深色模式换 token，不要简单反色。
- 状态不能只靠颜色区分：危险/成功/错误要加图标、文字或形状（红绿盲用户也能看懂）。
- 间距用 4 或 8 的倍数；圆角、阴影/描边各 2~3 档；同一种元素圆角统一。
- 图片 / 头像给固定宽高比占位（避免加载时页面跳动）；`alt` 写清内容。
- **中文字体体积**：一套中文全字集动辄 3~10 MB，别整包塞进首屏。优先系统字体栈（`-apple-system, "PingFang SC", "Microsoft YaHei", "Noto Sans SC", sans-serif`）；必须自带字体时：① 子集化（只打包页面用到的字，常用字表 + 页面文案，工具如 fonttools / cn-font-split）；② 按 Unicode 区间拆分 + `unicode-range` 按需下载；③ 用 `woff2`；④ `font-display: swap`（先显示系统字，字体到了再换，避免白屏），标题等怕跳动的地方用 `optional` 或预加载 `<link rel="preload" as="font" crossorigin>`；⑤ 数字 / 西文单独用一个小体积西文字体，别为中文字体里的拉丁字符多下几 MB。
- 字体许可：OFL 字体可随产品嵌入但保留许可文件、不改字体名再发布、不单独卖；商用免费字体（MiSans、阿里巴巴普惠体等）按官网条款核一遍（详见 [`candidates-and-licenses.md`](candidates-and-licenses.md)）。

## 4. 状态与反馈

每个可交互组件都要考虑：默认、悬停（桌面）、聚焦、按下、禁用、加载中、出错、成功。每个数据页面都要考虑：加载中骨架、空状态、出错（可重试）、成功。

- 加载：> 300ms 才显示加载态；列表用骨架屏而不是整页转圈；按钮提交时在按钮内显示加载且**保持原宽度**，提交期间禁用防止重复点。
- 空状态：一句"是什么 + 为什么空 + 下一步做什么"，配一个主动作按钮。
- 出错：说清发生了什么 + 怎么改 + 重试入口；表单错误写在对应输入框旁边，别只用 toast。
- 成功：轻量 toast 或局部状态变化；不要每次成功都弹大窗。

### 反馈组件选型（打扰从轻到重）

| 组件 | 什么时候用 | 注意 |
| :--- | :--- | :--- |
| tooltip | 悬停/聚焦看补充说明（图标含义、快捷键） | 手机没有 hover，要点按也能出；内容别放关键操作 |
| toast | 操作结果的短暂提示，可带"撤销" | 2~4 秒自动消失；不要用它提示表单错误 |
| alert / 横幅 | 页面级持续提示（欠费、离线、权限未开） | 常驻到问题解决；可关闭 |
| popconfirm | 按钮旁的小气泡确认（如删除单条） | 只用于不可撤销的小破坏；按钮写清动作 |
| modal | 必须打断的短内容（确认、二次验证） | 宽度 400 / 520 / 720 常见；填表弹窗不要点蒙层关，要存草稿 |
| drawer | 长表单、详情、要边看主页面边改的内容 | 移动端可做成底部抽屉；注意滚动穿透 |
| 新页面 | 彻底换流程（下单付款、开户） | 有返回且保留上一步数据 |

**三条硬规则**

1. 能撤销就不弹二次确认：直接执行 + 带"撤销"的 toast 兜底（邮件归档、删草稿等）。
2. 必须确认时，按钮写清动作和后果："确认扣费并退票"、"删除订单"，不用"确定 / 取消"。
3. 填表 / 长内容的弹层：不要点蒙层就关；自动存草稿；关闭前提示未保存改动。

更多选型与文案可参考 `design-md` skill 的 `references/ui-feedback-components.md`（可选搭档，若已安装；没装见 SKILL.md「搭档 skill」一节）。

## 5. 动效

- 时长：微交互 120~200ms；进出场 200~300ms；页面转场 250~350ms；加载循环匀速。
- 缓动：进场 ease-out，离场 ease-in；弹跳 / 弹簧只给偶尔的趣味反馈，不要处处弹簧。
- 只动 `transform` / `opacity`；不要给长列表动 `width` / `height` / `top` / `left`；目标 60fps。
- 必须响应 `prefers-reduced-motion: reduce`：关掉位移、缩放、视差、自动轮播；保留必要的加载提示。

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.001ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.001ms !important;
    scroll-behavior: auto !important;
  }
}
```

- 一屏最多 1~2 个强动效；动效用来解释状态变化（从哪来、到哪去），不是遮挡内容。
- 自动播放的动画 / 轮播 / 音频要能暂停或默认不播。
- 16 种常见动效的名字、一句提示词（带时长 / 幅度参数）和避坑见 [`motion-glossary.md`](motion-glossary.md)：Spotlight、Scroll reveal、Border beam、Magnetic Button、Scrollytelling、3D Tilt、Text Scramble、Shimmer、Parallax、Count up、Hover lift、Typewriter、Stagger、Marquee、Spring、Easing。

## 6. 无障碍

- 用语义标签：`<button>`、`<a>`、`<label for>`、`<main>`、`<nav>`；可点击的 div 要补 `role`、`tabindex="0"`、键盘事件，能换按钮就换按钮。
- 键盘：Tab 顺序跟视觉顺序一致；`:focus-visible` 焦点框可见（别 `outline: none` 了事）；Esc 关闭弹层并把焦点还回触发按钮；modal 内焦点不要跑到背景。
- 异步状态 / toast 用 `aria-live="polite"`；图标按钮要有 `aria-label`。
- 不要禁止缩放（别写 `user-scalable=no` / `maximum-scale=1`）。
- 支持系统字体放大 / 200% 缩放后不丢内容。
- 动效、颜色之外，每个状态至少还有一种线索（文字/图标/形状）。

## 7. 文案

- 按钮 = 动词 + 对象（"保存地址"、"重新发送验证码"）；不要"确定 / 取消 / 是 / 否"。
- 错误提示 = 发生了什么 + 怎么解决（"手机号格式不对，请输入 11 位数字"）。
- 数字带单位、日期写清格式；金额注意千分位和小数位。
- 中英文之间可留空格；中文省略号用 `……`；不要让按钮宽度写死（英文/德文/大字号会溢出，预留约 30% 余量）。

## 8. 自检清单（交付前逐条过）

**布局与设备**

- [ ] 375px、390px、430px 手机宽度 + 1 个桌面/宽屏宽都看过：无横向滚动、无溢出、无重叠、无被截断文字。
- [ ] 顶部状态栏 / 刘海和底部 Home 指示条已避让（`viewport-fit=cover` + `env(safe-area-inset-*)`）。
- [ ] 底部导航不压住页面最后一行内容；键盘弹出不挡输入框。
- [ ] 长列表滚动正常；图片有宽高占位，加载后不跳版。
- [ ] 设置页：一项一行（名称左、控件右）、没有给整页再套卡片、组间留白 > 组内留白、删除类操作单独一组；顺序填写的表单是名称在上、输入框满行。
- [ ] 深色模式（若有）重新看过对比度和图片可读性。

**触控与键盘**

- [ ] 所有可点目标 ≥ 44×44（网页 48×48）px；相邻目标不挤在一起。
- [ ] 手机没有 hover 也能用；滑动/拖动手势有按钮替代。
- [ ] 桌面端多级悬停菜单：鼠标斜着移向子菜单不会被半路切走；键盘 / 触屏行为不变。
- [ ] 只用键盘能走完主流程；焦点框可见；Esc 关闭弹层；关闭后焦点回到原按钮。
- [ ] 弹窗内 Tab 不会跑到背景；弹窗打开后焦点进到弹窗里。

**状态与反馈**

- [ ] 默认 / 悬停 / 聚焦 / 按下 / 禁用、加载 / 空 / 出错 / 成功状态都做了。
- [ ] 表单提交有加载态并防重复提交；字段错误显示在字段旁。
- [ ] 表单控件选对：选项少用单选、多了下拉、要搜用自动补全；日期 / 数值 / 层级 / 多值各用对应控件；标签不是只有占位符；报错等失焦、写在框下、说清怎么改；必填项标红色星号，大部分都必填时反过来只标"选填"（详见 [`forms.md`](forms.md)）。
- [ ] 反馈组件按打扰程度选对（tooltip / toast / alert / popconfirm / modal / drawer / 新页面）。
- [ ] 能撤销的操作没有多余二次确认；必须确认的按钮写清动作和后果。

**可读性与动效**

- [ ] 正文对比度 ≥ 4.5:1，大字/图形/边框 ≥ 3:1；状态不只靠颜色。
- [ ] 正文 ≥ 15px（移动端）；标题层级 ≤ 3 级；行高 ≥ 1.4。
- [ ] 中文字体没有整包塞首屏：系统字体栈或子集化 / 按需加载 + `font-display`；慢网下先看到文字而不是空白，字体换上时不明显跳版。
- [ ] `prefers-reduced-motion` 生效；一屏强动效 ≤ 2 个；没有自动播放声音。
- [ ] 用到的动效叫得出名字、参数说清（见 [`motion-glossary.md`](motion-glossary.md)）；跑马灯 / 自动轮播可暂停；错峰间隔 ≤ 50~80ms；弹簧、视差、聚光灯没有满屏飞。
- [ ] 页面加载 / 切换在目标设备上流畅（无长任务卡顿）。

**素材与合规**

- [ ] 用到的素材来自 xiaxia-motion-library 或官方正规渠道；没有用来路不明的代码 / 图片 / 字体。
- [ ] 记录了素材来源、期号/组件 id、许可；需要署名的已署名；保留了 `LICENSE.txt`，以及包内 `vendor/` 第三方库（React / Three.js / anime.js / PixelFX 等）各自的许可文件。
- [ ] 没有直接把夏夏第 20 期的 CC BY-SA 照片放进闭源产品；字体许可已核对。
- [ ] 只复制了需要的 `effect.js` 等文件；断网可用；控制台无报错。
