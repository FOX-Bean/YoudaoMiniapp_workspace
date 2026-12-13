# 开发插件 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/quick/vscode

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

# 开发插件 [​](#开发插件)

## 插件主要特性 [​](#插件主要特性)

- 一键创建、编译 debug & Release 应用
- 模拟器实时预览 (支持边修改代码边预览)
- 应用一键更新至本地设备

## 1、安装插件 [​](#_1、安装插件)

### 1.1 从应用商店安装 [​](#_1-1-从应用商店安装)

在 VS Code 的插件市场中，搜索 ，选择点击安装即可 ![](../_assets/image/vscode_应用商店_e86c4142.png)

## 2、搭建开发环境 [​](#_2、搭建开发环境)

### 2.1 配置 aiot-vue-cli [​](#_2-1-配置-aiot-vue-cli)

- aiot-vue-cli 安装教程详见[链接](/quick/env)
- 若 aiot-vue-cli 未安装，会在 vscode 下边栏提示需要激活插件，点击 “激活插件” 会在浏览器中弹出如何安装 aiot-vue-cli 的教程。 ![](../_assets/image/vscode_aiotcli_conf_8c5e8e23.png)
- 重启 vscode

## 3、创建工程 [​](#_3、创建工程)

### 3.1 配置框架工程创建路径 (可选) [​](#_3-1-配置框架工程创建路径-可选)

●插件设置中Workspace Path 用于配置框架工程的创建路径，配置后用户创建的应用工程，默认会放到 Workspace Pat 中。若不配置，会将创建的工程放到~/haasui-works 路径下 ![](../_assets/image/vscode_haasui_conf2_3f5273b9.png)

### 3.2 点击创建工程按钮 [​](#_3-2-点击创建工程按钮)

点击 vscode 下边栏的 "+" 图标开始创建工程 ![](../_assets/image/vscode_conf_proj_create_49f19589.png)

### 3.3 输入项目名称 [​](#_3-3-输入项目名称)

按照实际项目名称命名即可 ![](../_assets/image/vscode_pro_name_83e7b1d2.png)

### 3.4 输入项目路径 [​](#_3-4-输入项目路径)

工作区路径即为源码路径 (注：此目录名称必须为连续的英文字符)

![](../_assets/image/vscode_proj_path_f1347464.png)

也可点击右上角的 “+” 号手动选择路径

### 3.5 完成工程创建 [​](#_3-5-完成工程创建)

在工程路径输入完毕后，按回车键即可创建工程

![](../_assets/image/vscode_pro_create_finish_f33a0f9b.png)

## 4、导入工程 [​](#_4、导入工程)

VsCode 工具栏 -> 文件 -> 打开文件夹 -> 选择要打开的工程 -> 点击打开即可

![](../_assets/image/vscode_pro_import_638ee213.png)

> Tip：导入已有工程，示例工程代码可以在入门案例中下载。

## 5、编译工程 [​](#_5、编译工程)

### 5.1 编译 Debug 版本 [​](#_5-1-编译-debug-版本)

点击 Debug 版本的编译图标即可

![](../_assets/image/vscode_debug_c1492fd9.png)

稍等片刻，就能看到编译结果，编译出来的 amr 包在应用的根路径下

![](../_assets/image/vscode_debug_path_945b53fe.png)

注：amr 包可以通过应用升级服务进行在线升级，具体见[应用升级](/system_env_compile/update)服务推送给设备

### 5.2 编译 Release 版本 [​](#_5-2-编译-release-版本)

点击 Release 版本的编译图标即可

![](../_assets/image/vscode_release_9e75102d.png)

稍等片刻，就能看到编译结果，编译出来的 amr 包在应用的根路径下

![](../_assets/image/vscode_release_path_c1cd26cd.png)

注：amr 包可以通过应用升级服务进行在线升级，具体见[应用升级](/system_env_compile/update)服务推送给设备

## 6、启动模拟器预览 [​](#_6、启动模拟器预览)

[详细见链接](/app/simulator/intro)

## 7、应用更新至设备 [​](#_7、应用更新至设备)

[详细见链接](/system_env_compile/update)

## 8、异常情况列举 [​](#_8、异常情况列举)

**Windows 平台第一次 cnpm install 时间太长，模拟器一直在启动状态：：**

![](../_assets/image/vscode_cnpm_install_32ad9822.png)![](../_assets/image/vscode_cnpm_running_82011589.png)

这两种情况都是由两个问题引起： **1.node 版本太低** 解决方法：到 <http://nodejs.cn/download/> 下载最新 nodejs 版本建议 v16+，目前最新 v18 + 也可以使用 **2.powershell 权限受限** 解决方法：

1. 以管理员身份运行 PowerShell，如下

   ![](../_assets/image/powershell_2fd178d8.png)
2. 在 PowerShell 终端输入如下命令开启权限

   ![](../_assets/image/powershell2_80d8d982.png)

Pager

[上一页更多支持](/quick/addts)

[下一页命令行工具](/quick/commandline)
