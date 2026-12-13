# Falcon 小程序框架介绍 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/intro

---

[跳到内容](#VPContent)

[![](_assets/image/logo_d869fed2.ico)有道词典笔OS开发文档](/)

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

# **Falcon**小程序框架介绍 [​](#falcon小程序框架介绍)

## 定位 [​](#定位)

是一套跨平台的轻量级应用引擎，包含UI显示框架、多应用&多服务能力、应用热更新、系统API扩展等能力，且

它利用JS语言低门槛和API标准化大幅度降低了嵌入式带屏硬件上应用的研发难度

目前支持Linux、MacOS、Windows、Ubuntu、RTOS系统(AliOS Things、平头哥Yoc)等系统上运行

## 理念 [​](#理念)

移动开发模式，全面拥抱 JavaScript 开源生态，且系统服务通过统一的 JSAPI，**实现一端开发，多端运行策略**

![](_assets/image/理念_fe4c4d8f.png)

## 框架特色 [​](#框架特色)

![](_assets/image/框架特色_935b6a8f.png)

## 组件效果 [​](#组件效果)

![](_assets/image/组件效果_feb5645d.gif)

## Chrome 浏览器体验 [​](#chrome-浏览器体验)

UI 效果，可以通过浏览器体验，[请点击网站](/demo)

该模拟器是 emscripten 编译的 WASM，用到共享内存，需要 `SharedArrayBuffer`，而浏览器只在跨源隔离下才提供它。若服务端未下发 `Cross-Origin-Opener-Policy` / `Cross-Origin-Embedder-Policy`，页面会由 service worker 补上并自动刷新一次，这是正常的。首屏需下载约 17 MB 资源，请耐心等待。

## 框架介绍 [​](#框架介绍)

多应用单页 / 多页动态卡片VUE.JS 前端框架 (60% 前端开发者使用)JS 运行框架渲染框架应用运行容器SKIAOPENGL热更新包管理渲染渲染CSS跨平台接口![](_assets/image/框架介绍_bdd867d5.png)

#### 前端框架能力 [​](#前端框架能力)

- 前端框架：采用 Vue.js(v2.6.12) 开源框架, 实现了 W3C 标准的标签和样式子集
- CSS 样式：详细见[链接](/app/css/common/common)
- 前端组件：详细见[链接](/app/ui/base)

#### 应用框架能力 [​](#应用框架能力)

- 多应用能力：引入类似 android 应用理念，可以将 IoT 场景里将复杂的业务进行拆成多个应用，独立运行降低资源开销，当应用退出后则会回收内存资源
- 热更新能力：支持应用的独立升级 (不依赖 OTA 升级)，实现应用更加敏捷的版本迭代 (包含 so 库)
- 包管理能力：实现对不同应用的管理，基于该模块可以扩展出，可以实现三方应用的在线安装功能

#### 图形框架能力 [​](#图形框架能力)

- 图片解码：支持 jpeg、png 解码能力
- 字体：支持 FreeType2 矢量字库
- 支持 Lottie、SVGA 动画特效
- 视频图层合并：支持 Video 层与 OSD 层叠加，目前建议自带视频硬件合成 (可有效降低 CPU 占用率)
- GPU 硬件加速：支持通过 GreenUI 图形框架的 Canvas api，实现对不同渲染引擎的对接，通过扩展 OGLES 接口，实现对 GPU 硬件加速支持

## 支持平台系统 [​](#支持平台系统)

AliOS Things、Linux、Window、MacOS 系统

## 推荐硬件 [​](#推荐硬件)

- X2500
- X2600

Pager

[上一页文档介绍](/aboutfile)

[下一页垂直产品演示效果](/show)
