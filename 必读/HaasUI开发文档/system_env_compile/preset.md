# 设备预置包配置说明 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/system_env_compile/preset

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

# 设备预置包配置说明 [​](#设备预置包配置说明)

关键字

启动、系统应用、预置包

# 应用appid 标识说明 [​](#应用appid-标识说明)

- 目前该框架上跑的应用appid 开头为80， 且为12位，例如 8080231029760206， 建议一起遵守该标识
- vscode插件创建的应用会创建唯一appid，所以大家可以放心使用

## 说明 [​](#说明)

- home应用：**必须配置**
- 系统第一次启动后会去解压local\_package.json配置的应用包，解压到{MINIAPP\_DATAROOT}/data/mini\_app/pkg下
- 支持amr解压后的预置应用包启动方案

# 预置包配置 [​](#预置包配置)

预置包配置文件:local\_packages.json

在该文件中配置预置包信息.刷机包需要修改对应刷机包工程下的local\_packages.json文件.

设备端对应的文件为:/etc/miniapp/resources/local\_packages.json

注意:

- 请把所有本地预置包都在这里配上,并且设置好对应的应用包"Path"路径.
- Path如果是amr文件，安装时会进行解压安装到/data缓存目录；如果是已解压好的文件夹，则直接在当前目录安装。
- 本地应用创建时会默认创建appid，且可修改

配置说明:

json

```
{
  
  "version": "0.0.2",	//当前预置包配置版本.如果做整包升级,请更新此版本号.包管理模块会检查版本号判断是否需要重新安装预置包
  "PackageList": [	//预置包信息列表.把所有本地预置包都配上
    {
      "id": "8080231029760206",		//包id,请和服务端包id保持一致
      "Name": "home",	//应用名
      "Category": "HOME",	//标识,如果是桌面请配置为"HOME",标识开机时默认启动应用.
      "Path": "path/to/packages/8180000000000020.amr"	//预置包路径
    },
    {
      "id": "8180000000000023",
      "Name": "guide",
      "Category": "GUIDE", //开机向导，如果是开机向导,请配置为"GUIDE"，第一次开机时会启动
      "Path": "resources/presetpkgs/8180000000000023"  //应用包路径（已解压的目录，配合Zip:false一起使用）
      "Zip": false     // 预置应用是否为压缩Zip模式（安装是否免解压）
    },
    {
      "id": "8180000000000021",
      "Name": "setting",
      "Category": "",
      "Path": "resources/presetpkgs/8180000000000021.amr"
    },
    {
      "id": "8180000000000022",
      "Name": "下拉面板",
      "Category": "TOP_PANEL",
      "Path": "resources/presetpkgs/8180000000000022.amr"
    }
  ]
}
```

# 桌面和开机向导说明 [​](#桌面和开机向导说明)

**开机向导**："Category": "GUIDE"； 如果存在该应用，在设备第一次开机时会进入该应用，在完成开机向导流程并进入桌面应用后，不会再启动(还原出厂设置后，首次启动还会继续启动开机向导)

**桌面**："Category": "HOME"，默认开机后进入的应用

# 支持Category跳转 [​](#支持category跳转)

当系统应用配置

[参考页面跳转文档](/app/event/jump)

# 预置包包更新 [​](#预置包包更新)

如果local\_packages.json里面配置的包发生了更改，需要改一下version（+1即可），包管理模块会检查版本号以判断是否需要重新安装预置包。

Pager

[上一页Linux系统库依赖](/system_env_compile/linux)

[下一页应用更新](/system_env_compile/update)
