# <canvas> | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/app/ui/canvas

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

# <canvas> [​](#canvas)

## 简介 [​](#简介)

`<canvas>` 组件用来创建画布组件。

**基本用法**

html

```
<template>
  <div>
    <canvas ref="canvas" />
  </div>
</template>

<script>
export default {
  mounted() {
    let context = typeof createCanvasContext === 'function' ? createCanvasContext(this.$refs.canvas) : this.$refs.canvas.getContext('2d');
    context.fillStyle = "red";
    context.fillRect(0, 0, 100, 100);
  },
};
</script>
```

## 子组件 [​](#子组件)

`<canvas>` 不支持子组件。

## 属性 [​](#属性)

| key | 类型 | 描述 | 默认值 | 备注 |
| --- | --- | --- | --- | --- |
| `width` | number | 画布宽度 | 300 | 需>0 |
| `height` | number | 画布高度 | 150 | 需>0 |

## 样式 [​](#样式)

#### 通用样式 [​](#通用样式)

支持所有**通用样式**

- 盒模型
- `flexbox` 布局
- `position`
- `opacity`
- `background-color`

## 事件 [​](#事件)

- **通用事件** 支持所有**通用事件**。

## canvas接口 [​](#canvas接口)

### 颜色、样式 [​](#颜色、样式)

| 接口 | 类型 | 描述 | 备注 |
| --- | --- | --- | --- |
| `fillStyle` | Color/Gradient | 设置填充绘画的样式 | ctx.fillStyle="white"|grad |
| `strokeStyle` | Color/Gradient | 设置线条绘画的样式 | ctx.strokeStyle="white"|grad |
| `createLinearGradient()` | function | 创建线性渐变（用在画布内容上） | ctx.createLinearGradient(x0,y0,x1,y1)x0: 渐变开始点的 x 坐标y0: 渐变开始点的 y 坐标x1: 渐变结束点的 x 坐标y1: 渐变结束点的 y 坐标 |
| `createRadialGradient()` | function | 创建放射状/环形的渐变（用在画布内容上） | ctx.createRadialGradient(x0,y0,r0,x1,y1,r1)x0: 渐变开始圆的 x 坐标y0: 渐变开始圆的 y 坐标r0: 开始圆的半径x1: 渐变结束圆的 x 坐标y1: 渐变结束圆的 y 坐标r1: 结束圆的半径 |
| `addColorStop()` | function | 规定渐变对象中的颜色和停止位置 | grad.addColorStop(stop,color)stop: 介于 0.0 与 1.0 之间的值，表示渐变中开始与结束之间的位置。color: 在结束位置显示的 CSS 颜色值 |

### 线条样式 [​](#线条样式)

| 接口 | 类型 | 描述 | 备注 |
| --- | --- | --- | --- |
| `lineWidth` | number | 设置线条宽度，单位px | ctx.lineWidth=5 |
| `lineCap` | Enum | 设置线条的结束线帽样式 | ctx.lineCap='butt|round|square' |
| `lineJoin` | Enum | 设置线条交叉的拐角样式 | ctx.lineJoin='bevel|round|miter' |
| `miterLimit` | number | 设置最大斜接长度，lineJoin=miter时生效 | ctx.miterLimit=10 |

### 矩形 [​](#矩形)

| 接口 | 类型 | 描述 | 备注 |
| --- | --- | --- | --- |
| `rect()` | function | 创建矩形 | ctx.rect(0,0,100,100) |
| `fillRect()` | function | 填充矩形 | ctx.fillRect(0,0,100,100) |
| `strokeRect()` | function | 绘制矩形(无填充) | ctx.strokeRect(0,0,100,100) |
| `clearRect()` | function | 清除矩形像素 | ctx.clearRect(0,0,100,100) |

### 路径 [​](#路径)

| 接口 | 类型 | 描述 | 备注 |
| --- | --- | --- | --- |
| `fill()` | function | 填充当前路径 | ctx.fill() |
| `stroke()` | function | 绘制当前路径(无填充) | ctx.stroke() |
| `beginPath()` | function | 开始或重置一条路径 | ctx.beginPath() |
| `closePath()` | function | 关闭路径(从当前点到起始点) | ctx.closePath() |
| `moveTo()` | function | 把路径移动到画布中的指定点，不创建线条 | ctx.moveTo(100,100) |
| `lineTo()` | function | 添加一个新点，然后在画布中创建从该点到最后指定点的线条 | ctx.lineTo(100,200) |
| `clip()` | function | 从原始画布剪切当前路径尺寸的区域 | ctx.clip() |
| `quadraticCurveTo()` | function | 创建二次贝塞尔曲线 | ctx.quadraticCurveTo(cpx,cpy,x,y)cpx: 控制点的 x 坐标cpy: 控制点的 y 坐标x: 结束点的 x 坐标y: 结束点的 y 坐标 |
| `bezierCurveTo()` | function | 创建三次贝塞尔曲线 | ctx.bezierCurveTo(cp1x,cp1y,cp2x,cp2y,x,y)cp1x: 第一个控制点的 x 坐标cp1y: 第一个控制点的 y 坐标cp2x: 第二个控制点的 x 坐标cp2y: 第二个控制点的 y 坐标x: 结束点的 x 坐标y: 结束点的 y 坐标 |
| `arc()` | function | 创建弧/曲线（用于创建圆形或部分圆） | ctx.arc(x,y,r,sAngle,eAngle)x: 圆的中心的 x 坐标。y: 圆的中心的 y 坐标。r: 圆的半径。sAngle: 起始角，以弧度计。（弧的圆形的三点钟位置是 0 度）。eAngle: 结束角，以弧度计。 |
| `arcTo()` | function | 创建两切线之间的弧/曲线 | ctx.arcTo(x1,y1,x2,y2,r)x1: 弧的起点的 x 坐标。y1: 弧的起点的 y 坐标。x2: 弧的终点的 x 坐标。y2: 弧的终点的 y 坐标。r: 弧的半径。 |

### 转换 [​](#转换)

| 接口 | 类型 | 描述 | 备注 |
| --- | --- | --- | --- |
| `scale()` | function | 缩放当前绘图至更大或更小 | ctx.scale(0.5,0.5) |
| `rotate()` | function | 旋转当前绘图 | ctx.rotate(angle)angle: 旋转弧度 |
| `translate()` | function | 平移当前绘图 | ctx.translate(10,10) |
| `transform()` | function | 替换绘图的当前转换矩阵 | ctx.transform(a,b,c,d,e,f)a: 水平缩放绘图b: 垂直倾斜绘图c: 水平倾斜绘图d: 垂直缩放绘图e: 水平移动绘图f: 垂直移动绘图 |
| `setTransform()` | function | 将当前转换重置为单位矩阵。然后运行transform() | ctx.setTransform(a,b,c,d,e,f) |

### 文本 [​](#文本)

| 接口 | 类型 | 描述 | 备注 |
| --- | --- | --- | --- |
| `font` | String | 设置当前文字样式 | ctx.font="font-style font-weight font-size"font-style: normal/italic(可选)font-weight: normal/bold(可选)font-size: 字号，像素单位 |
| `fillText()` | function | 在画布上绘制“被填充的”文本 | ctx.fillText(text,x,y,maxWidth)text: 文本字符串x: 开始绘制文本的 x 坐标位置y: 开始绘制文本的 y 坐标位置maxWidth: 可选。允许的最大文本宽度，以像素计。 |
| `strokeText()` | function | 在画布上绘制文本（无填充） | ctx.strokeText(text,x,y,maxWidth)同fillText |
| `measureText()` | function | 返回包含指定文本宽度的对象 | ctx.measureText(text).widthtext: 要测量的文本字符串result: width 测量的文本宽度 |

### 图像 [​](#图像)

| 接口 | 类型 | 描述 | 备注 |
| --- | --- | --- | --- |
| `drawImage` | function | 向画布上绘制图像 | ctx.drawImage(img,sx,sy,swidth,sheight,x,y,width,height)img: 要使用的图像(image标签)sx: 可选。开始剪切的 x 坐标位置。sy: 可选。开始剪切的 y 坐标位置。swidth: 可选。被剪切图像的宽度。sheight: 可选。被剪切图像的高度。x: 在画布上放置图像的 x 坐标位置。y: 在画布上放置图像的 y 坐标位置。width: 可选。要使用的图像的宽度。（伸展或缩小图像）height: 可选。要使用的图像的高度。（伸展或缩小图像） |

### 像素操作 [​](#像素操作)

| 接口 | 类型 | 描述 | 备注 |
| --- | --- | --- | --- |
| `createImageData` | function | 创建新的、空白的 ImageData 对象 | ctx.createImageData(width,height) |
| `getImageData()` | function | 返回 ImageData 对象，该对象为画布上指定的矩形复制像素数据 | ctx.getImageData(x,y,width,height) |
| `putImageData()` | function | 把图像数据（从指定的 ImageData 对象）放回画布上 | ctx.putImageData(imgData,x,y)x: ImageData 对象左上角的 x 坐标，以像素计。y: ImageData 对象左上角的 y 坐标，以像素计。 |

### 合成 [​](#合成)

| 接口 | 类型 | 描述 | 备注 |
| --- | --- | --- | --- |
| `globalAlpha` | Number | 设置当前透明值，全局生效 | ctx.globalAlpha=0.5 |
| `globalCompositeOperation` | Enum | 设置混合模式，新图像如何绘制到已有的图像上 | ctx.globalCompositeOperation="source-over|source-atop|source-in|source-out|destination-over|destination-atop|destination-in|destination-out|lighter|copy|xor"source-over: 默认值，在目标图像上显示源图像。 |

### 其他 [​](#其他)

| 接口 | 类型 | 描述 | 备注 |
| --- | --- | --- | --- |
| `save()` | function | 保存当前环境的状态 | ctx.save() |
| `restore()` | function | 返回之前保存过的路径状态和属性 | ctx.restore() |

Pager

[上一页<richtext>](/app/ui/richtext)

[下一页<lottie>](/app/ui/lottie)
