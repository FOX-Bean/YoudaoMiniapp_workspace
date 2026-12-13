# 页面自适应与模块自适应 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/practice/ui/adaptive

---

[跳到内容](#VPContent)

[![](../../_assets/image/logo_d869fed2.ico)有道词典笔OS开发文档](/)

搜索文档`K`

 Main Navigation [首页](/)[快速开始](/quick/simple)[工程实践](/practice/)[POSC官网](https://posc.net/)

主题

菜单

返回顶部

 Sidebar Navigation 搜索文档`Ctrl``K`

## 介绍

[文档介绍](/aboutfile)

[**Falcon**小程序框架介绍](/intro)

[垂直产品演示效果](/show)

[请我喝杯奶茶](/support)

## 快速开始

[简单上手流程](/quick/simple)

[开发环境安装](/quick/env)

[更多支持](/quick/addts)

[开发插件](/quick/vscode)

[命令行工具](/quick/commandline)

[miniapp\_cli指令介绍](/quick/cli)

## 应用开发

[应用生命周期](/app/life)

[全局&应用对象](/app/global)

[系统输入法调用](/app/keyboard)

### UI组件

[前端基础组件](/app/ui/base)

[<div>](/app/ui/div)

[<text>](/app/ui/text)

[<image>](/app/ui/image)

[<scroller>](/app/ui/scroller)

[<image-frame>](/app/ui/image-frame)

[<input>](/app/ui/input)

[<textarea>](/app/ui/textarea)

[<slider>](/app/ui/slider)

[<richtext>](/app/ui/richtext)

[<canvas>](/app/ui/canvas)

[<lottie>](/app/ui/lottie)

[<qrcode>](/app/ui/qrcode)

[<modal>](/app/ui/modal)

[<seekbar>](/app/ui/seekbar)

[图片扩展功能](/app/pic)

### CSS样式

[通用样式](/app/css/common/common)

[盒模型](/app/css/common/box)

[Flexbox](/app/css/common/flex)

[Transition](/app/css/common/transition)

[Transform](/app/css/common/transform)

[线性渐变](/app/css/common/line_grad)

[阴影(box-shadow)](/app/css/common/shadow)

[其它基本样式](/app/css/common/other)

[文本样式](/app/css/text)

[字库配置](/app/css/font)

[CSS单元](/app/css/css-base)

[CSS动画](/app/css/css-animation)

[Less支持](/app/css/less)

[CSS切换-多主题切换](/app/css/theme)

[多分辨率自适应机制](/app/css/css-screen)

### 事件

[通用组件事件](/app/event/common)

[页面跳转](/app/event/jump)

[全局事件](/app/event/global)

[模块事件](/app/event/model)

[左滑事件](/app/event/touch)

### 模拟器

[模拟器介绍](/app/simulator/intro)

[模拟器注意事项](/app/simulator/attention)

### 模块调用

[如何使用页面模块](/app/modelUse/use)

## JSAPI

[系统级别JSAPI](/jsapi/system/system)

### 文件&加解密

[fs-文件操作](/jsapi/system/file_crypto/fs)

[storage-kv存储](/jsapi/system/file_crypto/storage-kv)

[sqlite-数据库](/jsapi/system/file_crypto/sqlite)

[zip-压缩/解压](/jsapi/system/file_crypto/zip)

[crypto-加解密](/jsapi/system/file_crypto/crypto)

### 容器框架服务

[nav-页面导航](/jsapi/system/falcon/nav)

[应用和页面管理](/jsapi/system/falcon/pages)

[am-应用栈管理](/jsapi/system/falcon/am)

[pm-应用包管理](/jsapi/system/falcon/pm)

[updater-应用升级](/jsapi/system/falcon/updater)

### JSAPI扩展方案-v2

[JSAPI - hello模块封装讲解](/jsapi/ext/hello)

[JSAPI - 入参和解析](/jsapi/ext/params)

[JSAPI-如何编译](/jsapi/ext/compile)

[容器框架服务](/jsapi/env/main)

[容器全局信息](/jsapi/env/global)

[模拟器混入mkck jsapi代码](/jsapi/mock_jsapi)

[JSAPI私有库与共享库使用说明](/jsapi/jsapi_use_mode)

[编译不同arch架构下私有库的amr包方案](/jsapi/arch)

## 开源案例

[公版案例](/opensource/case1)

[智能闹钟](/opensource/case2)

[智能空调](/opensource/case3)

[时钟](/opensource/case4)

[智能手表](/opensource/case5)

[厂测案例](/opensource/case6)

## 优化&调试

### chrome调试

[App调试技巧](/debug/chrome/app)

[使用chrome浏览器调试](/debug/chrome/chrome)

[DOM节点调试](/debug/chrome/dom)

### 性能优化

[性能调试分析](/debug/performance/analysis)

[卡片圆角性能损耗](/debug/performance/loss)

### 内存调试

[内存泄漏分析](/debug/memory/leak)

[应用内存泄漏问题排查一](/debug/memory/leak_screen)

### 测试相关

[monkey测试](/debug/test/monkey)

## 系统环境&编译

[系统配置](/system_env_compile/sys_conf)

[不同系统适配要求](/system_env_compile/ui_fit)

[Linux系统库依赖](/system_env_compile/linux)

[设备预置包配置说明](/system_env_compile/preset)

[应用更新](/system_env_compile/update)

## PStore 应用市场 · 授权 SDK

[SDK 总览 / 命令表](/pstore/README)

[上手教程（免费 + 付费）](/pstore/GUIDE)

[协议与威胁模型](/pstore/SPEC)

[密钥文件说明](/pstore/keys/README)

[版本变更](/pstore/CHANGELOG)

## 工程实践

[章节导览](/practice/)

[构建流程](/practice/build)

[开发格式规范](/practice/dev-standards)

[新功能接入清单](/practice/feature-checklist)

[多语言（i18n）接入](/practice/i18n)

[从 JSAPI 到页面](/practice/tutorial)

### 原生扩展 API

[通用约定](/practice/jsapi/)

[FileSystem（文件）](/practice/jsapi/filesystem)

[Database（SQLite）](/practice/jsapi/database)

[Wifi（无线网络）](/practice/jsapi/wifi)

### 组件库

[组件清单](/practice/components/)

[药丸开关](/practice/components/pill-switch)

[轻提示与加载](/practice/components/feedback)

[折线图](/practice/components/line-chart)

### 界面与状态

[悬浮标签栏](/practice/ui/floating-dock)

[持久化与内存态](/practice/ui/persistence)

[页面与模块自适应](/practice/ui/adaptive)

## FAQ

[开发环境](/faq/env)

[配置alias目录别名](/faq/alias)

本页内容

# 页面自适应与模块自适应 [​](#页面自适应与模块自适应)

同一份代码要跑在屏幕尺寸差别很大的设备上：有的横屏接近 16:9，有的接近 4:3，分辨率从几百到 1920 都有。这篇讲两件事——**页面怎么按比例缩放**，以及**JS 模块怎么在不同能力、不同尺寸下保持可用**。

## 两个层面 [​](#两个层面)

| 层面 | 要解决的问题 | 手段 |
| --- | --- | --- |
| 页面 | 设计稿只有一版，设备尺寸五花八门 | 设计基准 + 等比缩放 + 越界约束 |
| 模块 | 同一模块要在不同尺寸、不同能力上工作 | 能力探测 + 尺寸注入 + 兜底链 |

两者都建立在一个前提上：**拿到的是布局尺寸，不是 framebuffer 像素**。这两者在带屏设备上经常不相等，用错就会出现「按 1280 排的版在 480 的屏上溢出」。

## 一、页面自适应 [​](#一、页面自适应)

### 1. 定一个设计基准 [​](#_1-定一个设计基准)

所有设计值都按同一块画布来画，比如 **960×266**。代码里把它写成常量：

ts

```
export const DESIGN_SIZE = { width: 960, height: 266 };
```

之后所有写死的尺寸都理解为「设计值」，实际渲染时统一乘一个系数。

### 2. 三级取尺寸 [​](#_2-三级取尺寸)

不能假设 `window.innerWidth` 存在，也不能假设 `$falcon.env` 一定可用。所以要按可靠度排一个顺序：

ts

```
export function getPageSize(element?: any) {
  // 1. 能测到容器就用容器（浏览器预览、有 DOM 的环境）
  try {
    const rect = element?.getBoundingClientRect?.();
    const size = validSize(rect);
    if (size) return size;
  } catch {}

  // 2. 设备提供的布局尺寸
  try {
    const env = typeof $falcon !== 'undefined' ? $falcon.env : undefined;
    const size = env && validSize({ width: env.deviceWidth, height: env.deviceHeight });
    if (size) return size;
  } catch {}

  // 3. 兜底：设计基准
  return { ...DESIGN_SIZE };
}
```

`validSize` 是一道保险：宽高必须是有限数且 ≥ 100，否则返回 `null` 继续往下走。没有它，偶发的 0 宽会让整个页面算出一堆 `NaN`，最后表现为一片空白。

### 3. 缩放系数只取一次 [​](#_3-缩放系数只取一次)

ts

```
const scale = Math.min(screenW / DESIGN_SIZE.width, screenH / DESIGN_SIZE.height);
```

用 `min` 而不是分别缩放，是为了保持元素比例不变形。再做限幅，避免极端尺寸把界面拉得过大或过小：

ts

```
const k = Math.max(0.8, Math.min(2.5, scale));
```

| 限幅 | 作用 |
| --- | --- |
| 下限 0.8 | 超小屏上文字不至于小到不可读 |
| 上限 2.5 | 超大屏上不至于一行只有三个字 |

### 4. 落地写法 [​](#_4-落地写法)

组件里把尺寸放进 `data`，用 `computed` 得到 `scale`，模板里按 `设计值 × scale` 算真实像素：

ts

```
data() {
  return { screenW: getPageSize().width, screenH: getPageSize().height };
},
computed: {
  scale(): number {
    const s = Math.min(this.screenW / 960, this.screenH / 266);
    return Math.max(0.8, Math.min(2.5, s));
  },
  panelWidth(): string {
    return `${Math.round(520 * this.scale)}px`;
  },
},
```

三条纪律：

1. **一律 `Math.round`**：亚像素在小尺寸屏上会糊边，1px 边框尤其明显；
2. **尺寸在挂载后补测一次**：`data` 初始化时 `$el` 还没挂，用 `$nextTick` + `getPageSize(this.$el)` 更准；
3. **显示时再刷新**：像 Toast 这种「弹出时才显示」的组件，在 `show()` 里重新取一次尺寸，能躲开旋转、分屏、窗口缩放。

### 5. 坐标与越界约束 [​](#_5-坐标与越界约束)

按设计基准算出来的位置，在等比缩放的屏上可能超出边界（尤其是贴边弹出的面板）。两段通用逻辑：

ts

```
// 高度不够时收缩，够时不干预
export function fitNavPanelHeight(preferred, pageHeight, toggleSize, gap) {
  return Math.max(0, Math.min(preferred, pageHeight - toggleSize - gap - 20));
}

// 把矩形夹在页面内
export function constrainNavBox(left, top, page, box) {
  if (page.height >= DESIGN_SIZE.height && page.width >= box.width) return { left, top };
  return {
    left: Math.max(0, Math.min(page.width - box.width, left)),
    top: Math.max(0, Math.min(page.height - box.height, top)),
  };
}
```

注意第二个函数的第一行：**只有可能越界时才夹**。无脑 clamp 会让本来贴边的面板在大屏上被挪走，看起来像「位置算错了」。

### 6. 和 CSS 的分工 [​](#_6-和-css-的分工)

| 放在哪 | 适合 |
| --- | --- |
| CSS 里写死 px | 不随屏幕变化的细节：1px 分割线、圆角、图标线宽 |
| `设计值 × scale` | 间距、字号、面板宽高、动画位移 |
| 百分比 / flex | 撑满剩余空间的部分 |

一个常见错误是「所有尺寸都乘 scale」，包括 1px 边框——结果小屏上边框消失、大屏上边框变成 3px。**线宽和圆角通常不该参与缩放。**

## 二、模块自适应 [​](#二、模块自适应)

### 1. 能力探测优先于机型判断 [​](#_1-能力探测优先于机型判断)

模块之间差异的不只是尺寸，还有「这台设备有没有这个能力」。判断顺序应该是：

ts

```
// 推荐：探测能力
if (gm.startTextEdit) { /* 有输入法 */ }

// 避免：写死机型
if (model.name === '某型号') { /* ... */ }
```

写死机型意味着每出一款新硬件都要改代码；探测能力则是「有就用，没有就降级」。

### 2. 机型信息的三个来源 [​](#_2-机型信息的三个来源)

确实需要机型时，按「从准到泛」取三个来源，任何一个缺失都能降级：

| 来源 | 例子 | 特点 |
| --- | --- | --- |
| 固件上报的产品码 | `PROD-1234` 这类编码 | 最准，直接对应 SKU |
| 设备树的板名 | `厂商 SoC 板卡名` | 覆盖绝大多数硬件 |
| SoC 型号 | `vendor,chip` 形式 | 最泛，只能用于粗分类 |

关键约定：**映射表只填验证过的值，未知时显示原始码而不是猜**。猜错的机型会导致错误的能力判断，比不判断更糟。

ts

```
// 示意：命中就返回，没命中就给原始值
function resolveModel(raw: string): string {
  return MODEL_MAP[raw] ?? raw;
}
```

### 3. 模块怎么拿到尺寸 [​](#_3-模块怎么拿到尺寸)

三种模式，按模块类型选：

| 模式 | 适合 | 实现 |
| --- | --- | --- |
| 模块自己测 | 全屏浮层（Toast、Loading） | 组件内部 `getPageSize()`，自己算 scale |
| 父组件传入 | 原生渲染下拿不到布局的元素（canvas 图表） | `width` prop 由父级测量后传入 |
| 全局共享 | 同一页面多个组件要用同一套缩放 | 工具函数导出 `getScale()`，各处调用 |

图表这类模块要特别注意：原生元素上 `getBoundingClientRect` 可能不存在或返回 0，所以**必须由父级把内容宽度传进来**，模块自己只负责按这个宽度画。

### 4. 画布模块的像素对齐 [​](#_4-画布模块的像素对齐)

canvas 有两套尺寸：属性 `width/height` 是像素缓冲区，CSS `width/height` 是显示尺寸。两者不一致就会糊。

ts

```
const dpr = window.devicePixelRatio || 1;

canvas.width = Math.round(logicalWidth * dpr);
canvas.height = Math.round(logicalHeight * dpr);
canvas.style.width = `${logicalWidth}px`;
canvas.style.height = `${logicalHeight}px`;

ctx.scale(dpr, dpr);   // 之后按逻辑坐标画即可
```

设备上通常 `dpr = 1`，但同一份代码在浏览器预览里可能是 2，不做这层处理就会出现「设备上正常、浏览器里发虚」。

### 5. 常量集中，避免散落 [​](#_5-常量集中-避免散落)

模块里所有与尺寸有关的数值都提到文件顶部：

ts

```
const PANEL_MAX_W = 360;
const PANEL_H = 48;
const SCROLL_THRESHOLD = 16;
const TOP_ZONE = 24;
```

好处是调整时只改一处，也方便和样式里的 `transition` 时长对齐——**动画时长写在 CSS，触发阈值写在 JS，两边必须同步**，否则会出现「滑了一半才收起来」的割裂感。

### 6. 兜底链 [​](#_6-兜底链)

任何自适应逻辑都要能回答「如果拿不到信息怎么办」：

```
精确能力探测 → 按尺寸推断 → 设计基准
```

举例：取不到设备尺寸时用 960×266 渲染，界面会偏大但功能完整；探测不到输入法能力时，隐藏「重命名」入口而不是让按钮点了没反应。

## 三、常见坑 [​](#三、常见坑)

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| 小屏内容溢出、大屏缩成一团 | 混用了 framebuffer 像素和布局尺寸 | 统一走 `getPageSize()` |
| 首屏尺寸为 0，界面全挤在左上 | 在 `data()` 里就取容器尺寸 | 挂载后 `$nextTick` 补测 |
| 1px 边框忽粗忽细 | 边框也乘了 scale | 线宽、圆角不参与缩放 |
| 旋转/分屏后布局错乱 | 尺寸只取了一次 | 显示时或 `resize` 时重新取 |
| 图表糊、坐标错位 | canvas 缓冲区尺寸与 CSS 尺寸不一致 | 按 dpr 同步两套尺寸 |
| 新机型功能错乱 | 写死机型判断 | 改成能力探测，机型只做展示 |
| 弹出层跑到屏幕外 | 没有做越界约束 | `constrainNavBox` 一类逻辑 |
| 阈值与动画不同步 | JS 阈值和 CSS 时长各改各的 | 常量集中，注释互相指向 |

## 四、自测清单 [​](#四、自测清单)

- [ ] 设计基准尺寸下，界面与设计稿一致
- [ ] 最小可能尺寸下：文字可读、按钮可点、内容不溢出
- [ ] 最大可能尺寸下：元素不过度放大，留白合理
- [ ] 缩放系数正好落在 0.8 / 2.5 边界时表现正常
- [ ] 拿不到设备尺寸时（兜底到设计基准）仍可用
- [ ] 能力缺失时，相关入口隐藏或给出明确提示，而不是静默失败
- [ ] 画布类模块在 dpr=1 与 dpr=2 下都清晰
- [ ] 弹出层贴边时不会被裁掉，也不会被无谓挪走

Pager

[上一页持久化与内存态](/practice/ui/persistence)

[下一页开发环境](/faq/env)
