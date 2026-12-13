# 关于 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/aboutfile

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

# 关于 [​](#关于)

## 这份文档是什么 [​](#这份文档是什么)

这是一份面向**有道词典笔OS**（WalOS HaaS UI）的应用开发文档，覆盖从第一次跑起页面，到写原生扩展、调试性能、打包上架的完整链路。

文档面向三类读者：

- **前端开发者**：想用 Vue / CSS 直接写设备界面；
- **系统与固件开发者**：想知道框架怎么跑起来、JSAPI 怎么扩展、编译产物怎么组成；
- **第三方应用作者**：想把自己的应用装到设备上，或接入应用市场。

## 内容范围 [​](#内容范围)

| 栏目 | 讲什么 | 适合谁 |
| --- | --- | --- |
| [快速开始](/quick/simple) | 建工程、跑第一个页面、命令行工具与编辑器插件 | 所有人 |
| 应用开发 | UI 组件、CSS 样式、事件模型、生命周期 | 前端 |
| JSAPI | 系统能力调用方式、架构与私有库说明 | 前端 / 系统 |
| 调试与优化 | Chrome 远程调试、性能分析、内存泄漏排查 | 前端 |
| 系统环境 & 编译 | 系统配置、库依赖、预置包、OTA 更新 | 固件 / 系统 |
| [工程实践](/practice/) | 构建流程、接入清单、i18n、组件与状态管理 | 工程维护者 |
| PStore 应用市场 | License SDK、免费与付费上架流程 | 应用作者 |

## 文档来源 [​](#文档来源)

本仓库的正文改编自**杭八识 WalOS HaaS UI 开发文档**，在此基础上补充了工程实践、调试案例与常见问题的整理。

原文档描述的框架能力仍然有效；本仓库新增的部分以「工程实践」为主，代码片段做过脱敏，去掉了具体项目名、机型代号与内部路径，保留可以直接照做的结构与思路。

## 本地运行 [​](#本地运行)

bash

```
pnpm install          # 或 npm install
pnpm docs:dev         # 本地开发，热更新
pnpm docs:build       # 构建静态站点
pnpm docs:preview     # 预览构建产物（自带 COOP/COEP，WASM 示例需要）
```

关于预览脚本

`docs:preview` 用了仓库内的 `scripts/preview-coi.mjs`，会给 `/sim/*` 下发 `Cross-Origin-Opener-Policy` 与 `Cross-Origin-Embedder-Policy`。浏览器模拟器依赖 `SharedArrayBuffer`，没有这两个头会白屏。

## 反馈与补充 [​](#反馈与补充)

发现内容有误、示例跑不通、或者想补一篇案例，可以在文档仓库提 Issue 或 PR。补充内容时请遵守两条约定：

1. 代码片段只保留结构与关键几行，不贴完整实现；
2. 不写入具体项目名、机型代号、内网地址与凭据。

## 免责声明 [​](#免责声明)

- 文档中的示例代码仅用于说明用法，直接用于生产环境前请自行验证。
- 涉及**刷机、分区读写、系统配置修改**的操作有变砖风险，请在明确知道后果的前提下操作，并提前备份。
- 框架能力与接口以对应固件版本的实际情况为准；文档与实现冲突时，以实现为准。

---

> 最后更新：2026-11

## 支持这份文档 [​](#支持这份文档)

> 喝水不忘挖井人。

框架的知识来自公开文档，工程实践部分是一台设备一台设备试出来的。如果这份文档帮你省下了几天时间，可以请作者喝杯水——金额随意，心意到了就好。

![微信赞赏码](_assets/image/wechat_0efe7dba.jpg)

微信

![支付宝赞赏码](_assets/image/alipay_7d60b253.jpg)

支付宝

也感谢每一位帮忙纠错、补案例、提 Issue 的人，你们的反馈让这份文档一直在更新。

更多说明见[请我喝杯奶茶](/support)。

Pager

[下一页**Falcon**小程序框架介绍](/intro)
