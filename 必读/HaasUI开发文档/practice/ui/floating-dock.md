# 悬浮标签栏（FloatingDock） | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/practice/ui/floating-dock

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

# 悬浮标签栏（FloatingDock） [​](#悬浮标签栏-floatingdock)

底部居中的胶囊形标签栏。向下滚动时收起，向上滚动或回到顶部时展开。实现是一个 **mixin**：页面提供 `tabs` 与 `activeTab`，绑定 `@scroll`，剩下的交给它。

可下载

[floatingDock.ts](/examples/ui/utils/floatingDock.ts)

## 状态机 [​](#状态机)

收起不是简单改透明度，而是一串有先后顺序的相位：

| 相位 | 画面 | 可点击 |
| --- | --- | --- |
| `bar` | 完整胶囊，标签可点 | 是 |
| `collapse` | 两端向中间收缩，收成一个圆（显示当前标签图标） | 否 |
| `orbOut` | 圆旋转一圈并向下缩出视野 | 否 |
| `orbIn` | 圆从下往上转回来 | 否 |

展开是反着走一遍。这样做的原因是：原生渲染器上直接改高度或透明度会有跳变，而「收缩成圆 → 转走」两段式动画观感连续。

## 滚动联动 [​](#滚动联动)

ts

```
data() {
  return { tabs: [{ label: t('home.tools') }, { label: t('home.system') }], activeTab: 0 };
}
```

html

```
<scroller @scroll="onScroll">
  <!-- 内容 -->
</scroller>
```

规则：

| 条件 | 行为 |
| --- | --- |
| 向下滚动超过阈值（16 px） | 收起 |
| 向上滚动超过阈值 | 展开 |
| 距顶部小于 24 px | 强制展开 |
| 滚动方向频繁抖动 | 阈值过滤，不切换 |

所有阈值集中成常量，并和样式里的 `transition` 时长对齐——动画时长写在 CSS，逻辑里只负责切相位。

## 几何 [​](#几何)

- 胶囊宽度上限 360 px，水平居中，左右各留 16 px；
- 高亮块宽度 = 胶囊宽 / 标签数 − 内缩 × 2，随 `activeTab` 平移；
- 收起后的圆直径等于胶囊高度，这样收缩过程看起来是同一个形状在变。

## 点击反馈 [​](#点击反馈)

- 高亮块滑到目标位置（不是瞬移）；
- 被点的图标先缩小再弹回，给出「已响应」的即时反馈；
- **拖拽与点击要区分**：手指滑动后松手不应触发切页，用一个 tap guard 在 `touchstart`/`touchend` 之间判断位移。

## 常见问题 [​](#常见问题)

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| 收起后点不到 | 收起态仍绑定了点击 | 相位非 `bar` 时忽略点击 |
| 一滚动就抖 | 阈值太小，或方向判断用了绝对位置 | 用「本次 scrollTop − 上次」判断方向 |
| 回到顶部不展开 | 只判断了方向，没判断位置 | 位置小于阈值时无条件展开 |
| 动画不连贯 | 逻辑时长与 CSS 时长不一致 | 两端用同一组常量 |

## 与页面滚动的配合 [​](#与页面滚动的配合)

`FloatingDock` 依赖页面的 `scroll` 事件，所以它和[顶部导航栏的自动隐藏](/practice/dev-standards)其实是同一个模式的两种应用：**滚动方向 → 界面元素的显隐相位**。写新组件时可以复用同一套判断逻辑，只是相位和动画不同。

Pager

[上一页折线图](/practice/components/line-chart)

[下一页持久化与内存态](/practice/ui/persistence)
