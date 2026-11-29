# 内存泄漏分析 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/debug/memory/leak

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

# 内存泄漏分析 [​](#内存泄漏分析)

# 快速开始 [​](#快速开始)

开启[DevTool调试功能](/debug/chrome/chrome#devtools-连接方式)

## img [​](#)

# 判定页面内存泄漏 [​](#判定页面内存泄漏)

## 背景 [​](#背景)

当前是否存在内存泄漏，如果明确有才有进一步分析的价值。

## 页面内存说明 [​](#页面内存说明)

当我们打开一个页面时，内存会有所增加，主要来自两个方面：

1. import page.js 时，页面作为一个 js模块被 js引擎加载，这个 js 模块作为代码段在内存中一直被持有。
2. 获取到 PageClass 后构造页面实例，即进行 new PageClass，并构造 Vue 组件（包含vnode 树，DOM 树等）。但是这个页面实例在页面退出时会被完整销毁。

因此**第一次进出页面**，内存略微上涨是因为 js 模块加载原因导致，**不算内存泄漏**。

**第二次进出页面，如果内存上涨则一定是内存泄漏**。

## 定位方法1（推荐） [​](#定位方法1-推荐)

通过 miniapp\_cli 抓两次内存大小，前后比较

1. 第一次进出页面后
2. 第二次进出页面后

运行命令

vue

```
miniapp_cli memoryUsage
```

通过分析 memory used COUNT一栏，前后对比数量是否有明显增加来判定内存泄漏。

![img](../../_assets/image/leak_2_36666c6b.png)

## 定位方法2 [​](#定位方法2)

通过 devtools 的两次 heapsnapshot 对比功能可确定是否有新增内存对象，用来判定页面内存是否有泄漏

如下我们抓两次内存heap 两两比较

1. 第一次进出页面后
2. 第二次进出页面后

仅关注 #Delta 一列，即数量增量，可以看到两次进出每个类别都是 0，因此没有内存泄漏。

![img](../../_assets/image/leak_3_5e8bf931.png)

## 一个泄漏的例子 [​](#一个泄漏的例子)

我们既能定位页面进出的内存情况，也可以定位页面内的内存情况。

比如这个例子，在同一页面切换两个tab，对页面组件进行 v-if 创建和销毁，几次操作后发现内存有所上涨。

![img](../../_assets/image/leak_4_2ffde0d2.png)

# **定位新增对象** [​](#定位新增对象)

## 背景 [​](#背景-1)

判定有内存泄漏后，对比内存时发现增加了几个，但具体增加了哪几个？需要选定哪个对象进一步分析？

## 问题 [​](#问题)

借页面内泄漏问题说明

![img](../../_assets/image/leak_5_154add17.png)

如上图，其中 Element 元素明显不应该泄漏，因为 VNode都已经释放干净，其中有6个增加，但是展开后发现好多新增，并不是增量 #Delta 列表，而是全部新增#New & 删除#Delete 列表。

比如第一个对象 ID 为 @11825，它在 #New 这列标注黑点，但下面同样ID @11825 对象在 #Delete 列也标注黑点。因此没有做两两抵消后的 Delta 列表。

![img](../../_assets/image/leak_6_7ad2d46f.png)

此时需要使用 DevTools Summary 界面中的新增 Object 筛选功能

注意到这里的 Object 数量并不等于如上 Delta 数量 +6，是合理的，这 17 个对象确实是两次 heap 间增加并且没有被释放的。但依然需要小心选择，有些是因为操作新建的，其他才是应该释放而没被释放的内存泄漏点。

一般 ID 越小的对象，应该是内存泄漏点，因为两个页面切换，切过去创建一堆（ID较小），切回来创建一堆（ID较大）。

因此通过 Object 排序，我们选择 @27797 该对象分析。

注：内存对象的 ID 标记仅在 dump 过程发生，因此切到内存泄漏页面时临时 dump 一次但结果不用，这样强制将泄漏内存对象的 ID 先行绑定为小一些的 ID 号。

![img](../../_assets/image/leak_7_375d5e35.png)

![img](../../_assets/image/leak_8_f54351fc.png)

# 分析对象引用关系 [​](#分析对象引用关系)

## 背景 [​](#背景-2)

通过 heap快照对比，我们确定了泄漏对象，此时需要确定引发泄漏的关键点。

即分析 支配树（Dominator Tree），再次贴图：

![img](../../_assets/image/leak_9_992410a1.png)

## 问题 [​](#问题-1)

DevTools 可以完整展示支配树信息，需要掌握基础的工具使用方法才能进一步分析支配树。

## 分析 [​](#分析)

如下是一个页面泄漏例子，针对 Vue 分类中的**第一个 Vue 实例**来分析：

1. 上半部分，列出的是**它持有（引用）的所有对象。**
2. 1. 例如：Vue@28567 通过属性 $el 持有 Element@27873 对象
3. 点击该节点时，在下半部分列出**持有（引用）该Vue对象的所有集合**。
4. 1. 例如：$root 关系（下半部分向下数第7个对象），为 VueComponent@28575 对象通过 $root 属性持有Vue@27873
5. 展开下半部分某一节点，整条链持有关系**从下到上**，**最终持有到该Vue对象**。
6. 1. 例如：Object@28143通过 click 属性持有 Object@28225，又通过 handler 属性持有 FuncCtor / invoker@28305 构造函数，而该 invoker 函数通过闭包关系[var\_ref] 持有我们分析的这个对象 Vue@28567

注：FuncCtor即构造函数ctor 在js中则是 class本身

至此我们可以清晰的看到围绕 Vue@27873 这个对象的支配树。

![img](../../_assets/image/leak_10_818f399c.png)

## 技巧 [​](#技巧)

分析引用关系的关键在于找出被分析对象与GCRoot 之间路径中的关键引用节点，比如去掉关系3~5 则 5、6 节点就会被释放。

如上图 Distance 则为该节点到 GCRoot 的距离，整条链断开关键节点即可达到解决内存泄漏问题的目的。

![img](../../_assets/image/leak_11_b07a12a3.png)

比如下图是典型被分析对象 Vue@28567 到 Distance 1 的整条链路，通过切断 Array@6675 通过属性 **ob** 向上的引用关键节点，就解决了内存泄漏问题。

并且下半部分 Retainers界面中默认 Distance 就是从递减排序，因此通常我们展开第一个引用节点时，就是到 GCRoot Distance 最小的整条链路。

![image.png](../../_assets/image/leak_12_905a419f.png)

Pager

[上一页卡片圆角性能损耗](/debug/performance/loss)

[下一页应用内存泄漏问题排查一](/debug/memory/leak_screen)
