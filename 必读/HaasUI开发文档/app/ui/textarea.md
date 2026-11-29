# <textarea> | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/app/ui/textarea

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

# <textarea> [​](#textarea)

## 简介 [​](#简介)

`<textarea>` 组件用来创建接收用户输入字符的多行输入组件。 `textarea` 组件的工作方式目前只支持 普通文本，暂不支持比如 url，email，tel 等。

**基本用法**

html

```
<template>
	<textarea ref="textarea" class="textarea" @input="input" @confirm="confirm" :value="value" />
</template>
<script>

export default {
  data() {
    return {
      value: 'textarea'
    };
  },
  mounted() {
    this.$refs.textarea.getCursorPosition(r => {
			console.log('cursorPosition=' + r);
    });
  },
  methods: {
    input(v) {
      console.log('input', v);
    },
    confirm(v) {
      console.log('confirm', v);
    }
  },
};
```

## 子组件 [​](#子组件)

`<textarea>` 不支持子组件。

## 属性 [​](#属性)

| key | 类型 | 描述 | 默认值 | 备注 |
| --- | --- | --- | --- | --- |
| value | string | 组件的默认内容 |  |  |
| autofocus | boolean | 布尔类型的数据，表示是否在页面加载时控件自动获得输入焦点 |  |  |
| cursorColor | Color | 设置光标的颜色 | rgba(255,255,255,0.5) |  |
| cursorSize | number | 设置光标的宽度 | 2 |  |
| softInputEnable | boolean | 是否支持弹出系统软键盘 | false |  |
| showCursor | boolean | 是否持续显示光标 | false |  |

## 样式 [​](#样式)

#### color [​](#color)

字符颜色。默认值是 #000

#### font-size [​](#font-size)

字符颜色。默认值是 32px

#### 通用样式 [​](#通用样式)

支持所有通用样式

- 盒模型
- flexbox 布局
- position
- opacity
- background-color

查看 **组件通用样式**

## 事件 [​](#事件)

- **通用事件** 支持所有**通用事件**。
- **input**. 当输入状态时，会不断触发。
- - @param value: 当前文本。
- **confirm**. 当输入完成时触发。
- - @param value: 当前文本。
- **focus**. 当输入框获得焦点时。
- **blur**. 当输入框丢失焦点时。

约束

目前不支持 this.$el(id).value = '' 这种方式改写 input value。只支持在 `<textarea>` 组件的 input、change 事件中改写。

## 扩展 [​](#扩展)

### appendText(text) [​](#appendtext-text)

从当前光标位置追加文本。

### popBack() [​](#popback)

从当前光标位置往前删除一个字符。

### commitText(text) [​](#committext-text)

替换全部文本。

### commitComplete() [​](#commitcomplete)

触发confirm事件。

### getValue(callback) [​](#getvalue-callback)

获取当前文本内容。

### getCurrentLineValue(callback) [​](#getcurrentlinevalue-callback)

获取当前光标位置所在行的文本内容。

### getCurrentLine(callback) [​](#getcurrentline-callback)

获取当前光标位置所在行的文本内容，文本index以及光标在当前行中的位置。

### setCurrentLineValue(text) [​](#setcurrentlinevalue-text)

设置当前光标所在行的文本内容，会触发文本重新布局。

### replaceValue(pos, len, text) [​](#replacevalue-pos-len-text)

替换部分文本内容。

### getCursorPosition(callback) [​](#getcursorposition-callback)

获取当前光标位置。

### setCursorPosition(index) [​](#setcursorposition-index)

设置当前光标位置。

### moveCursor(direction) [​](#movecursor-direction)

移动指针位置，prev/next/up/down。

Pager

[上一页<input>](/app/ui/input)

[下一页<slider>](/app/ui/slider)
