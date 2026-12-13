# <image> | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/app/ui/image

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

# `<image>` [​](#image)

## 显示效果 [​](#显示效果)

![image.png](../../_assets/image/image_82349ed8.gif)

## 简介 [​](#简介)

`<image>` 用于在界面中显示单个图片。

- 在代码中请使用 `<image>` 标签, 。
- 默认框架提供**mini-glide** 图片下载模块。
- `<image>` 必须指定样式中的宽度和高度。
- `<image>` 不支持内嵌子组件。

## 基本用法 [​](#基本用法)

vue

```
<template>
  <image style="width:500px;height:500px" src="https://vuejs.org/images/logo.png" />
</template>
```

## 子组件 [​](#子组件)

`<image>`不支持子组件。

## 样式 [​](#样式)

支持**通用样式**。

WARNING

width, height 和 src必须被提供，否则图片无法渲染。

## 属性 [​](#属性)

| 属性名 | 类型 | 值 | 默认值 |
| --- | --- | --- | --- |
| resize | String | cover / contain / stretch | stretch |
| src | String |  | - |

### resize [​](#resize)

- contain：缩放图片以完全装入`<image>`区域，可能背景区部分空白。
- cover：缩放图片以完全覆盖`<image>`区域，可能图片部分看不见。
- stretch：默认值. 按照`<image>`区域的宽高比例缩放图片。

resize属性和background-size的理念很相似。

### src [​](#src)

要显示图片的 URL，该属性是 `<image>` 组件的强制属性。如果要显示设备文件系统上的图片，可使用file://图片绝对路径 来显示。

#### 支持的图片格式 [​](#支持的图片格式)

目前已支持的图片格式 JPEG、PNG、GIF、BMP等图片格式

#### 网络图片 [​](#网络图片)

vue

```
<template>
  <image style="width:500px;height:500px" src="https://vuejs.org/images/logo.png" />
</template>
```

#### 应用图片 [​](#应用图片)

vue

```
<template>
  <image class="image" resize="contain" :src="require('./images/image1.png')" />
</template>
```

#### 本地图片 [​](#本地图片)

html

```
<template>
  <img src="file:///userdata/DictPenData/userAvatar.jpeg" />
</template>
```

#### 图片下载-图片扩展功能 [​](#图片下载-图片扩展功能)

某些业务需要将网上图片下载到本地，框架提供了将该图在CLI编译时下载到应用包编译中，解决无网络情况下图片加载问题

javascript

```
require('http://a.png?download')
```

#### 图片转成Base64-图片扩展功能 [​](#图片转成base64-图片扩展功能)

某些业务希望能更快的加载图片，框架提供了将该图片在CLI编译时转换成Base64的功能，提升图片显示速度

javascript

```
require('http://a.png?base64')  //网络图片
or
require('./a.png?base64')      //本地图片
```

## 事件 [​](#事件)

- **通用事件**. 参见**通用事件**

### `load` [​](#load)

当加载完成 `src` 指定的图片时，`load`事件将被触发。

**事件对象**:

- `success`: {Boolean} 标记图片是否成功加载。
- `size`: {Object} 加载的图片大小对象，属性列表：
- - `naturalWidth`: {Number} 图片宽度，如果图片加载失败则为0。
  - `naturalHeight`: {Number} 图片高度，如果图片加载失败则为0。

#### 处理 `load` 事件 [​](#处理-load-事件)

在 `<image>` 标签上绑定 `load` 事件：

vue

```
<image @load="onImageLoad" src="path/to/image.png"></image>
```

增加事件处理函数：

javascript

```
export default {
  methods: {
    onImageLoad (event) {
      if (event.success) {
        // Do something to hanlde success
      }
    }
  }
}
```

Pager

[上一页<text>](/app/ui/text)

[下一页<scroller>](/app/ui/scroller)
