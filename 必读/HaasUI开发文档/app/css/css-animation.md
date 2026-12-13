# 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/app/css/css-animation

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

## CSS动画 [​](#css动画)

## 简介 [​](#简介)

应用支持通过Animation模块动画,也支持css3动画

Animation动画参考文档:页面模块-Animation

## css3动画 [​](#css3动画)

注意:

1.暂时不支持多个动画属性分开设置.如果有类似的需求,需要写成两个css样式.

2.transition不支持多个属性连写.

css

```
/*多个属性动画使用不同的配置,请分开使用多个样式写*/
.transition-demo1{
	transition: width 2000ms cubic-bezier(0.25, 0.1, 0.25, 1);
}
.transition-demo2{
	transition: height 2000ms linear;
}

/*下面的写法在打包时会提示错误*/
.transition-demo-wrong{
	transition: width 2000ms linear, height 1000ms ease;	/*编译提示错误*/
}
```

示例:

html

```
<template>
  <div class="main">
    <text class="title">css动画</text>
    <div class="anim-obj-wrap">
      <div :class="'anim-obj ' +  cls "></div>
    </div>
    <div class="button-wrap">
      <div
        class="button"
        @click="doAnim('anim-obj-move')">
        <text class="button-text">移动</text>
      </div>
      <div
        class="button"
        @click="doAnim('anim-obj-rotate')">
        <text class="button-text">旋转</text>
      </div>
      <div
        class="button"
        @click="doAnim('anim-obj-size')">
        <text class="button-text">尺寸</text>
      </div>
      <div
        class="button"
        @click="doAnim('anim-obj-bg')">
        <text class="button-text">背景颜色</text>
      </div>
      <div class="button" @click="reset()">
        <text class="button-text">复原</text>
      </div>
    </div>
  </div>
</template>
<script>
export default {
  data() {
    return {
      cls: "",
    };
  },
  methods: {
    doAnim(cls) {
      this.cls = cls;
    },

    reset() {
      this.cls = '';
    },
  },
};
</script>
<style scoped>
.main {
  justify-content: flex-start;
  align-items: flex-start;
  position:relative;
  background: #f7f7f7;
  display:flex;
  flex-direction: column;
}
.button-text{
  font-size:22px;
  line-height: 40px;
  color:#ffffff;
}
.button-wrap {
  display: flex;
  flex-direction: row;
  flex-wrap: wrap;
  align-items: center;
  background-color: #eee;
  margin-bottom: 20px;
}

.button{
  background-color: #7B72E9;
  border-color:#7B72E9;
  border-radius: 50px;
  height:40px;
  padding:0 20px;
  display: flex;
  align-items: center;
  color:white;
  margin:5px;
}

.title{
  font-weight: bold;
  font-size: 30px;
}
.anim-obj-wrap {
  height: 400px;
  display: flex;
  position: relative;
}

.anim-obj {
  position: relative;
  width: 100px;
  height: 100px;
  margin-left: 200px;
  margin-top: 200px;
  background-color: #999;
  justify-content: center;
  transition: all 2000ms cubic-bezier(0.25, 0.1, 0.25, 1);
}

.anim-obj-move {
  margin-left: 0px;
  margin-top: 0px;
}

.anim-obj-bg {
  background-color: #7b72e9;
}

.anim-obj-size {
  width: 200px;
  height: 200px;
}

.anim-obj-rotate {
  transform: rotate(360deg);
  transform-origin: center center;
}

</style>
```

Pager

[上一页CSS单元](/app/css/css-base)

[下一页Less支持](/app/css/less)
