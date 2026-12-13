# am-应用栈管理 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/jsapi/system/falcon/am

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

# am-应用栈管理 [​](#am-应用栈管理)

1. 概述

提供应用栈的管理机制

# 2. 模块使用方式 [​](#_2-模块使用方式)

javascript

```
import am from 'am'
```

## 2.1 应用预加载 [​](#_2-1-应用预加载)

为支持应用在开机启动时预加载，通过如下app.json配置（系统级应用生效），会在启动home前预启动该app

javascript

```
{
  "props": {
    "Preload": true
  }
}
```

# 3方法 [​](#_3方法)

## 3.1 getTopApp() [​](#_3-1-gettopapp)

获取栈顶appid **入参** 无

**调用示例**

javascript

```
import am from '$am';

let topApp = am.getTopApp();
```

## 3.2 moveToBack [​](#_3-2-movetoback)

将app在应用栈中下移，隐藏到后台（还在应用栈中）

**权限**

移动本应用可授权，移动其他应用需系统应用权限 **入参**

| 属性 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| appId | String | 否(为空表示移动本应用) | 要移动的应用的appId。 |

**调用示例**

javascript

```
import am from '$am';

am.moveToBack();
```

## 3.3 hide [​](#_3-3-hide)

将app移动到隐藏应用栈中，其他app退栈不会自动显示该app（需通过startApp重新加入）

**权限**

移动本应用可授权，移动其他应用需系统应用权限 **入参**

| 属性 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| appId | String | 否(为空表示移动本应用) | 要移动的应用的appId。 |

**调用示例**

javascript

```
import am from '$am';

am.hide();
```

## 3.4 closeApp [​](#_3-4-closeapp)

关闭指定app

**权限**

关闭本应用可授权，关闭其他应用需系统应用权限 **入参**

| 属性 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| appId | String | 否(为空表示移动本应用) | 要移动的应用的appId。 |
| forceFinish | bool | 否 | 是否强制退出，为false时，如果app存在持久化后台服务，app不会退出，只会界面退出 |

**调用示例**

javascript

```
import am from '$am';

am.closeApp(undefined, false);
```

## 3.5 hasWindowFocus [​](#_3-5-haswindowfocus)

本应用是否具有焦点窗口 **入参**

| 属性 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
|  |  |  |  |

**调用示例**

javascript

```
import am from '$am';

let focused = am.hasWindowFocus();
```

## 3.6 isAttachedToWindow [​](#_3-6-isattachedtowindow)

本应用当前是否有界面打开 **入参**

| 属性 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
|  |  |  |  |

**调用示例**

javascript

```
import am from '$am';

let attached = am.isAttachedToWindow();
```

# 4. 事件 [​](#_4-事件)

## 4.1 topApp [​](#_4-1-topapp)

栈顶应用变化

**调用示例**

javascript

```
import am from '$am';

am.on('topApp', r => {});
```

## 4.2 windowAttachState [​](#_4-2-windowattachstate)

本应用界面开启关闭事件

**调用示例**

javascript

```
import am from '$am';

am.on('windowAttachState', r => {});
```

Pager

[上一页应用和页面管理](/jsapi/system/falcon/pages)

[下一页pm-应用包管理](/jsapi/system/falcon/pm)
