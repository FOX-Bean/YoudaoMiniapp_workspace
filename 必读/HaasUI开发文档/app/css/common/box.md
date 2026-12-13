# 盒子模型 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/app/css/common/box

---

[跳到内容](#VPContent)

[![](../../../_assets/image/logo_d869fed2.ico)有道词典笔OS开发文档](/)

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

# 盒子模型 [​](#盒子模型)

## 简介 [​](#简介)

页面布局的盒模型基于 [CSS 盒模型](https://developer.mozilla.org/zh-CN/docs/Web/CSS/CSS_Box_Model/Introduction_to_the_CSS_box_model?spm=a2c7j.-zh-docs-styles-common-styles.0.0.3f9560fdvh2hYM)，每个 组件元素都可视作一个盒子。我们一般在讨论设计或布局时，会提到「盒模型」这个概念。

![img](../../../_assets/image/css-box_e5c6beba.png)

盒模型描述了一个元素所占用的空间。每一个盒子有四条边界：外边距边界 margin edge, 边框边界 border edge, 内边距边界 padding edge 与内容边界 content edge。这四层边界，形成一层层的盒子包裹起来，这就是盒模型大体上的含义。

**盒模型的 box-sizing 默认为 border-box**，即盒子的宽高包含内容、内边距和边框的宽度，不包含外边距的宽度。

默认是 `overflow:hidden`

下面的例子显示了盒模型的基本用法

html

```
<template>
  <div>
    <image src="..." style="width: 400; height: 200; margin-left: 20;"></image>
  </div>
</template>
```

## 宽度 [​](#宽度)

`width {length}`：默认值 0

## 高度 [​](#高度)

`height {length}`：默认值 0

## 内边距 [​](#内边距)

`padding {length}`：内边距，内容和边框之间的距离，默认值 0。与标准 CSS 类似，`padding` 支持简写，也可分解为以下四个：

- `padding {length}`: 上、下、左、右四边内边距，默认值 0
- `padding-left {length}`：左内边距，默认值 0
- `padding-right {length}`：右内边距，默认值 0
- `padding-top {length}`：上内边距，默认值 0
- `padding-bottom {length}`：下内边距，默认值 0

## 边框 [​](#边框)

### border-style [​](#border-style)

`border-style`设定边框样式，如果四个方向的边框样式不同，可分别设置：

- `border-style {string}`
- `border-left-style {string}`：可选值为 `solid` | `dashed` | `dotted`，默认值 `solid`
- `border-top-style {string}`：可选值为 `solid` | `dashed` | `dotted`，默认值 `solid`
- `border-right-style {string}`：可选值为 `solid` | `dashed` | `dotted`，默认值 `solid`
- `border-bottom-style {string}`：可选值为 `solid` | `dashed` | `dotted`，默认值 `solid`

支持的值如下：

- `solid`：实线边框，默认值 `solid`
- `dashed`：方形虚线边框
- `dotted`：圆点虚线边框

### border-width [​](#border-width)

`border-width`：设定边框宽度，非负值, 默认值 0，如果四个方向的边框宽度不同，可分别设置：

- `border-width {length}`：非负值, 默认值 0
- `border-left-width {length}`：非负值, 默认值 0
- `border-top-width {length}`：非负值, 默认值 0
- `border-right-width {length}`：非负值, 默认值 0
- `border-bottom-width {length}`：非负值, 默认值 0

### border-color [​](#border-color)

`border-color`：设定边框颜色，默认值 `#000000`，如果四个方向的边框颜色不同，可分别设置：

- `border-color {color}`：默认值 `#000000`
- `border-left-color {color}`：默认值 `#000000`
- `border-top-color {color}`：默认值 `#000000`
- `border-right-color {color}`：默认值 `#000000`
- `border-bottom-color {color}`：默认值 `#000000`

### border-radius [​](#border-radius)

`border-radius`：设置边框的圆角，默认值 0，如果四个方向的圆角弧度不同，可分别设置：

- `border-radius {length}`: 非负值, 默认值 0
- `border-bottom-left-radius {length}`：非负值, 默认值 0
- `border-bottom-right-radius {length}`：非负值, 默认值 0
- `border-top-left-radius {length}`：非负值, 默认值 0
- `border-top-right-radius {length}`：非负值, 默认值 0

WARNING

`border-radius`和`border-width`定义了圆心角为90度的椭圆弧的长轴和半长轴的大小。如果邻接两边`border-radius`(或`border-width`不一致，页面绘制的边框曲线可能不够平滑。

## 外边距 [​](#外边距)

`margin {length}`：外边距，元素和元素之间的空白距离，默认值 0。与标准 CSS 类似，`margin` 支持简写，也可分解为四边：

- `margin {length}`: 上、下、左、右四边外边距，默认值 0
- `margin-left {length}`：左外边距，默认值 0
- `margin-right {length}`：右外边距，默认值 0
- `margin-top {length}`：上外边距，默认值 0
- `margin-bottom {length}`：下外边距，默认值 0

Pager

[上一页通用样式](/app/css/common/common)

[下一页Flexbox](/app/css/common/flex)
