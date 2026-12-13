# 开发环境安装 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/quick/env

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

# 开发环境安装 [​](#开发环境安装)

## 安装 NodeJS(必须) [​](#安装-nodejs-必须)

- [英文官网](https://nodejs.org/)，建议版本 v16 + 或更高
- [中文官网下载](https://nodejs.org/zh-cn/download/)
- 安装后系统具有 node/ npm 两个命令
- 查看 nodejs 版本号，在终端中输入：

shell

```
node -v
```

tip: NodeJS 版本建议 16 稳定版本即可，具体可以[访问官网](https://nodejs.org/zh-cn/)

- 查看 npm 版本号，在终端中输入：

shell

```
npm -v
```

- [NodeJS 教程](https://www.runoob.com/nodejs/nodejs-tutorial.html) (仅参考)
- [npm 教程](https://www.runoob.com/nodejs/nodejs-npm.html) (仅参考)

## 安装 cnpm(推荐) [​](#安装-cnpm-推荐)

- 由于 npm 服务器不在国内，所以有时下载 JS 包时速度会慢一点，建议安装一下 cnpm 命令
- 安装命令：

shell

```
Linux/MacOS X:
sudo npm install -g cnpm --registry=https://registry.npmmirror.com

Windows:
npm install -g cnpm --registry=https://registry.npmmirror.com
```

- 查看 cnpm 版本号，在终端中输入：cnpm -v

## 安装 VSCode 开发 IDE(推荐) [​](#安装-vscode-开发-ide-推荐)

- JS 前端开发推荐安装 VSCode
- [官网地址](https://code.visualstudio.com/)，推荐在官网下载
- MacOS 系统 stable 最新版[下载地址](https://update.code.visualstudio.com/latest/darwin-universal/stable)
- Window 系统 stable 最新版[下载地址](https://update.code.visualstudio.com/latest/win32-x64-user/stable)
- Linux 系统 stable deb 最新版[下载地址](https://update.code.visualstudio.com/latest/linux-deb-x64/stable)

## 安装框架脚手架 [​](#安装框架脚手架)

框架脚手架提供项目创建、构建 Debug & Release 包、运行模拟器等能力

shell

```
Linux/MacOS X:
sudo cnpm i aiot-vue-cli -g

Windows:
cnpm i aiot-vue-cli -g
```

- 查看 aiot-cli 版本号，在终端中输入:

shell

```
aiot-cli -V
```

- windows 系统：如果无法打印版本，需要配置环境变量
- tip：强制安装某个版本

shell

```
cnpm install -g [email protected]
```

> 如果运行 cli 出现错误：Error: Cannot find moudle 'request'
>
> 可以尝试运行命令修复：cnpm install -g request semver prompts pump

## 删除框架脚手架 [​](#删除框架脚手架)

shell

```
cnpm uninstall aiot-vue-cli
```

## 模拟器下载 (推荐) [​](#模拟器下载-推荐)

- 模拟器自带一个演示 Demo，可以下载浏览
- Mac 模拟器[下载](https://github.com/penosext/Cloudpan/releases/download/simulator/haas-ui-simulator-mac-v2.zip) 未知本站没测试

  - 由于 Mac 电脑权限限制，zip 压缩包解压之后，在终端控制台进入模拟器文件夹下面，输入 ./appx 可运行该模拟器

  ![](../_assets/image/mac_simulator_2d04219e.png)
- Windows 模拟器[下载](https://github.com/penosext/Cloudpan/releases/download/simulator/haasui-simulator-windows-64_v1.4.zip) 可使用

  - 解压之后，进入模拟器文件夹下面，输入 .\appx.exe 可运行该模拟器
- Ubuntu(Linux)模拟器[下载](https://github.com/penosext/Cloudpan/releases/download/simulator/haas-ui-simulator-ubuntu.zip) 失败无法启动

  - 安装 sdl2： sudo apt-get install libsdl2-dev
- 模拟器配置及运行注意事项请参考[模拟器配置与运行](/app/simulator/intro)

Pager

[上一页简单上手流程](/quick/simple)

[下一页更多支持](/quick/addts)
