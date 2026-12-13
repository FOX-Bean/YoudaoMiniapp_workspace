# 轻提示与全屏加载 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/practice/components/feedback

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

# 轻提示与全屏加载 [​](#轻提示与全屏加载)

两个「全局反馈」组件，都以**函数调用 + 单例**的方式使用：页面模板里挂一个实例，业务代码里直接调函数，不经过 ref。

可下载

[ToastMessage.ts](/examples/ui/components/ToastMessage.ts)[ToastMessage.vue](/examples/ui/components/ToastMessage.vue)[Loading.ts](/examples/ui/components/Loading.ts)[Loading.vue](/examples/ui/components/Loading.vue)

## Toast：顶部滑入的轻提示 [​](#toast-顶部滑入的轻提示)

### 调用方式 [​](#调用方式)

ts

```
import {
  showError, showWarning, showSuccess, showInfo,
} from '../../components/ToastMessage';

showError('读取失败：文件不存在');
showSuccess('已保存');
showInfo('正在重试…', 3000);      // 第二个参数是持续时间（ms）
```

| 函数 | 语义色 | 典型用途 |
| --- | --- | --- |
| `showError` | 红 | 操作失败、异常被捕获 |
| `showWarning` | 黄 | 有风险但可继续（覆盖、权限不足的降级） |
| `showSuccess` | 绿 | 保存、复制、连接成功 |
| `showInfo` | 蓝 | 中性提示、进行中状态 |

### 行为 [​](#行为)

- 从顶部中央滑入，展开后停留，再收缩滑回顶部；
- 尺寸随屏幕等比缩放（设计基准 960×266）；
- 单行显示，宽度随文字增长，不做换行——**文案要短**；
- 默认停留 1500 ms，动画约 320 ms。

文案规则

Toast 是「结果通知」，不是「解释」。`showError(e.message)` 不如 `showError(\`保存失败：${e.message}`)`；但也不要把整个堆栈塞进去——超长文本会被截断。

## Loading：全屏遮罩 [​](#loading-全屏遮罩)

### 调用方式 [​](#调用方式-1)

ts

```
import Loading, { showLoading, setLoadingProgress, hideLoading } from '../../components/Loading';

showLoading('正在备份分区');              // 无进度
setLoadingProgress(45, '45.0 MB / 100.0 MB');  // 有进度
hideLoading();
```

| 函数 | 说明 |
| --- | --- |
| `showLoading(message?)` | 显示遮罩与转圈，可带一行文案 |
| `setLoadingProgress(percent, detail?)` | `percent` 0–100 显示进度条；负数隐藏进度条；`detail` 是第二行 |
| `hideLoading()` | 关闭 |

### 行为 [​](#行为-1)

- 全屏半透明遮罩，阻止底层点击；
- 尺寸与文字同样按屏幕缩放；
- 进度条适合「总量已知」的长任务：备份、刷写、下载。

### 长任务的正确写法 [​](#长任务的正确写法)

ts

```
showLoading('正在写入');
try {
  let done = 0;
  for (const chunk of chunks) {
    await write(chunk);
    done += chunk.length;
    setLoadingProgress(Math.round(done / total * 100), `${fmt(done)} / ${fmt(total)}`);
  }
} finally {
  hideLoading();          // 成功失败都要关
}
```

三件事

1. **`hideLoading` 放 `finally`**，否则异常时遮罩会一直盖着，用户只能强杀应用。
2. 进度回调不要每字节调一次，按百分比变化节流（例如每 1% 更新一次）。
3. 遮罩显示期间不要弹 Toast 又弹 Loading，两层叠在一起会互相遮挡。

## 两个组件的共同前提 [​](#两个组件的共同前提)

html

```
<template>
  <view class="container">
    <!-- 页面内容 -->
    <ToastMessage />
    <Loading />
  </view>
</template>
```

页面没挂实例时，函数调用**静默失败**（不报错、不显示）。接新页面时先把这两个标签贴上，再调函数。

Pager

[上一页药丸开关](/practice/components/pill-switch)

[下一页折线图](/practice/components/line-chart)
