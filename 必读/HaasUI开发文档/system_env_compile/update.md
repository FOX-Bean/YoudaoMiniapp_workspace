# 应用更新 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/system_env_compile/update

---

[跳到内容](#VPContent)

[![](../_assets/image/logo_d869fed2.ico)有道词典笔OS开发文档](/)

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

# 应用更新 [​](#应用更新)

真机一键更新，是指将开发好的应用包直接安装到设备(或模拟器)上以预览效果，避免重新刷机来预览效果，减少了应用安装和运行的难度

# 开启前提 [​](#开启前提)

#### 开启Debugger属性 [​](#开启debugger属性)

在/etc/miniapp/resources/cfg.json中添加debugger属性

{ "debugger": { "enable": true } }

#### CLI版本更新 [​](#cli版本更新)

- aiot-cli版本需要在1.0.6及以上
- 可通过sudo cnpm upload -g aiot-vue-cli@latest命令更新到最新版本
- aiot-cli check 可检查CLI版本

# 方案1 插件启动方式 [​](#方案1-插件启动方式)

在VSCode开发环境上，通过插件方式安装 & 启动应用，请确保设备已和电脑已连接至同一网段

- 注意：需要确保电脑和设备在同一个网段上(模拟器默认就是)，且5556的端口能访问(端口可以修改，模拟器默认打开的就是5556端口)

### 1.1 点击上传图标 [​](#_1-1-点击上传图标)

首先点击上传图标 ![img](../_assets/image/update_1_69394159.png)

### 1.2 输入设备IP地址 [​](#_1-2-输入设备ip地址)

在弹出来的对话框中，输入设备的IP地址，默认为127.0.0.1，可根据设备实际IP地址填入 ![img](../_assets/image/update_2_92305293.png)

Tip：**如果第二次点击未弹出设置IP地址，请重启一下VSCode，重新点击**

### 1.3 输入设备port号 [​](#_1-3-输入设备port号)

在弹出来的对话框中，输入设备的port号，一般不用输入，用默认的5556即可 ![img](../_assets/image/update_3_a913af5e.png)

### 1.4 输入要启动的页面名称 [​](#_1-4-输入要启动的页面名称)

在弹出来的对话框中，输入要启动的页面名称，一般不用输入，用默认的index即可 ![img](../_assets/image/update_4_2bd119a4.png)

### 1.5 上传应用 [​](#_1-5-上传应用)

在页面名称输入完毕后，按回车键即可上传编译好的应用至设备中 ![img](../_assets/image/update_5_306cf99b.gif)

# 方案2 adb启动方式 [​](#方案2-adb启动方式)

需要系统支持adb能力，通过adb指令安装和启动应用

#### 步骤 [​](#步骤)

- 推送amr包：adb push xxx.amr /tmp/xxx.amr
- 安装amr包：adb shell miniapp\_cli install /tmp/xxx.amr
- 启动该应用：adb shell miniapp\_cli start
- 注意：amr包需要使用绝对路径

#### 示例 [​](#示例)

adb push .falcon\_/8001234567890123.1\_0\_0.amr /tmp/app.amr adb shell miniapp\_cli install /tmp/app.amr 执行结果： install: {"appid": "8001234567890123", "payload": "{"path":"/tmp/app.amr"}", "ret": 0, "url": "/install"} adb shell miniapp\_cli start 8001234567890123 执行结果： start: {"payload": "{"appID":"8001234567890123"}", "ret": 0, "url": "/start"}

# 方案3 设备&SD卡启动方式 [​](#方案3-设备-sd卡启动方式)

对于无网络以及adb的终端设备，可以在设备上通过miniapp\_cli指令安装和启动应用

#### 步骤 [​](#步骤-1)

- 下载 or 推送amr包到设备（通过网络下载或者sd卡拷贝）
- 进入串口终端运行下列命令安装启动
- 安装amr包：miniapp\_cli install /mnt/sdcard/xxx.amr
- 启动该应用：miniapp\_cli start
- 注意：amr包需要使用绝对路径

Pager

[上一页设备预置包配置说明](/system_env_compile/preset)

[下一页SDK 总览 / 命令表](/pstore/README)
