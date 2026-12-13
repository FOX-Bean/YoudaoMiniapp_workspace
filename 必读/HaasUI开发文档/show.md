# 垂直产品演示效果 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/show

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

# **垂直产品演示效果** [​](#垂直产品演示效果)

### IoT带屏公板效果 [​](#iot带屏公板效果)

![](_assets/image/IoT带屏公板效果_702e50bd.png)

具体请下载视频 ：[框架演示效果视频. mov](/downloads/haas-ui-demo.mov)

## Chrome 浏览器体验 [​](#chrome-浏览器体验)

公板 UI 效果，可以通过浏览器体验，[请点击网站](/demo)

该模拟器是 emscripten 编译的 WASM，用到共享内存，需要 `SharedArrayBuffer`，而浏览器只在跨源隔离下才提供它。若服务端未下发 `Cross-Origin-Opener-Policy` / `Cross-Origin-Embedder-Policy`，页面会由 service worker 补上并自动刷新一次，这是正常的。首屏需下载约 17 MB 资源，请耐心等待。

## 词典笔 [​](#词典笔)

![](_assets/image/词典笔_6e5dc77c.gif)[商业化客户 - 优学派词典笔](https://detail.tmall.com/item.htm?id=649656608352&rn=9f9ed71ade0aadb9f0df71102ff1c83f&abbucket=4)[商业化客户 - 有道词典笔](https://detail.tmall.com/item.htm?id=680368334196&skuId=4878596525113&user_id=3643428960&cat_id=2&is_b=1&rn=68b03b24e8a33674c65f5e2e8ad0b861)

## 听力宝 [​](#听力宝)

![](_assets/image/听力宝_657a1e9b.png)

[商业化客户 - 有道听力宝](https://detail.tmall.com/item.htm?abbucket=1&id=666601380809&rn=3a5a2befecae663e6c7425f5974f0263&scene=taobao_shop&spm=a1z10.1-b-s.w5003-24933023705.3.679e58fdti8rfv)

## 带屏智能音箱 [​](#带屏智能音箱)

![](_assets/image/天猫精灵_59c18771.png)

产品：天猫精灵CCMINI

产品上线时间：2020年9月份

系统AliOS Things微内核版本

应用&显示框架：轻量级小程序框架V1.0

## 智能面板 [​](#智能面板)

![](_assets/image/智能面板_852ee840.gif)

## 门禁监控 [​](#门禁监控)

![](_assets/image/门禁监控_4cd06c6b.png)

(提供 Video 层与 UI 层的合成方案)

`<hole></hole>挖洞显示视频层`

## 阿里云商显棒 Malyan Dongle [​](#阿里云商显棒-malyan-dongle)

![](_assets/image/阿里云商显棒_61b86c0a.png)![](_assets/image/show-malyan-dongle_75a2adb7.png)

(支持音视频播放)

Pager

[上一页**Falcon**小程序框架介绍](/intro)

[下一页请我喝杯奶茶](/support)
