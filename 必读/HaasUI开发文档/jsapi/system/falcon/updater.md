# updater-应用升级 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/jsapi/system/falcon/updater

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

# updater-应用升级 [​](#updater-应用升级)

1. 概述

updater 模块用于检查应用升级情况，下载应用，升级应用

# 2. 模块使用方式 [​](#_2-模块使用方式)

javascript

```
import updater from 'updater'
```

# 3.方法 [​](#_3-方法)

## 3.1 getUpdateInfo [​](#_3-1-getupdateinfo)

检查应用升级情况

**入参**

异步接口：

| 属性 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| appid | String | 是 | 待检查appid。 |
| callback | Function | 否 | 检查后的回调函数。 |

callback参数：

| 属性 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| checkResult | Object | 否 | 检查结果 |
| state | int | 是 | 当前状态 |

state 列表：

| 值 | 含义 |
| --- | --- |
| ST\_UP\_TO\_DATE | 稳态，没有新的版本 |
| ST\_CHECK\_PENDING | 中间态，正在检查版本 |
| ST\_HAS\_NEW\_VERSION | 稳态，有新的版本 |
| ST\_DOWNLOADING | 中间态，正在下载 |
| ST\_DOWNLOAD\_DONE | 稳态，下载完成等待安装 |
| ST\_INSTALLING | 中间态，正在安装 |
| ST\_DOWNLOAD\_PAUSED | 稳态，下载已暂停 |

javascript

```
// 异步方法
updater.getUpdateInfo(appid, (updateInfo) => {
  console.log(`#######>> appid updateInfo ${JSON.stringify(updateInfo)}`)
  if (updateInfo.status === updater.ST_HAS_NEW_VERSION) {
    console.log(`可更新版本: ${updateInfo.checkResult.version} ${updateInfo.checkResult.desc}`)
  }
})
```

## 3.2 startDownload [​](#_3-2-startdownload)

下载应用包

**入参**

异步接口：

| 属性 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| appid | String | 是 | 带下载包appid |
| callback | Function | 否 | 回调函数 |

callback参数：

| 属性 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| result | int | 是 | 下载结果 |
| reason | int | 是 | 下载终止或暂停时对应的错误原因，见DownloadReason |

DownloadResult 列表：

| 属性名 | 含义 |
| --- | --- |
| DL\_ERROR | Deprecated 同 DL\_ABORTED |
| DL\_ABORTED | 下载终止 |
| DL\_SUCCESS | 下载完成 |
| DL\_ERROR\_ON\_GOING | 已经在下载 |
| DL\_PAUSED | 下载暂停 |

DownloadReason 列表

| 属性名 | 含义 |
| --- | --- |
| DL\_REASON\_ABORT\_INIT\_ERROR | 下载初始化失败导致下载终止 |
| DL\_REASON\_ABORT\_URL\_INACCESSIBLE | 下载地址不可访问导致下载终止 |
| DL\_REASON\_ABORT\_MD5\_MISMATCH | 下载文件的MD5与预期结果不匹配导致下载终止 |
| DL\_REASON\_ABORT\_UNKNOWN | 未知原因导致下载终止 |
| DL\_REASON\_PAUSE\_NETWORK\_BROKEN | 网络中断导致下载暂停 |
| DL\_REASON\_PAUSE\_INSUFFICIENT\_SPACE | 系统空间不足导致下载暂停 |
| DL\_REASON\_PAUSE\_IO\_EXCEPTION | 内部存储读写错误导致下载暂停 |
| DL\_REASON\_PAUSE\_UNKNOWN | 未知原因导致下载暂停 |

javascript

```
// 异步接口
updater.startDownload(appInfo.appid, (info) => {
  console.log(`download cb ${JSON.stringify(info)}`)
  if (info.result === updater.DL_SUCCESS) {
    console.log('下载成功')
  } else if (info.result === updater.DL_PAUSED){
    if(info.reason === updater.DL_REASON_PAUSE_NETWORK_BROKEN){
      console.log('网络连接不佳，升级包下载已暂停')
    }
  }
})
```

## 3.3 installUpdate [​](#_3-3-installupdate)

安装已下载好的应用包

**入参**

异步接口：

| 属性 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| appid | String | 是 | 待安装的appid |
| callback | Function | 否 | 回调函数 |

callback参数：

| 属性 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| result | int | 是 | 安装结果 |

InstallResult 列表：

| 属性名 | 含义 |
| --- | --- |
| INS\_ERROR\_INSTALLATION | 安装过程失败 |
| INS\_ERROR\_NO\_INSTALL\_PACKAGE | 没有已下载的更新包 |
| INS\_ERROR\_INSTALL\_ALREADY\_ON\_GOING | 已经在安装，重复调用 |
| INS\_ERROR\_NO\_UPDATE\_INFO | 没有此appid的更新上下文 |
| INS\_SUCCESS | 安装成功 |

javascript

```
// 异步接口
updater.installUpdate(appInfo.appid, (info) => {
  console.log(`installUpdate cb ${JSON.stringify(info)}`)
  if (info.result === updater.INS_SUCCESS) {
    console.log('安装成功')
  }
})
```

## 3.4 on 事件 [​](#_3-4-on-事件)

### 升级模块就绪事件 [​](#升级模块就绪事件)

当升级模块准备就绪后，即触发此事件。

此外，当应用注册此事件监听时、升级模块已经处于就绪状态，则此回调会被立即调用。

注意：升级模块就绪前，调用 getUpdateInfo 会直接回调失败。

**事件名**

ready

**回调函数入参**

无

javascript

```
updater.on("ready", ()=>{
    console.log("Updater is ready")
})
```

### 更新模块状态事件 [​](#更新模块状态事件)

**回调函数入参**

回调函数：

| 属性 | 类型 | 必填 | 描述 |
| --- | --- | --- | --- |
| topic | String | 是 | 监听事件类型 |
| callback | Function | 是 | 监听回调 |

GloablEvent 列表：

| 属性名 | 含义 |
| --- | --- |
| EVT\_UPDATE\_CHECK\_PENDING | 正在检查版本 |
| EVT\_UPDATE\_CHECK\_ERROR | 版本检查错误 |
| EVT\_GOT\_ALREADY\_UP\_TO\_DATE | 没有新版本 |
| EVT\_GOT\_NEW\_VERSION | 获取到新版本 |
| EVT\_DOWNLOAD\_PENDING | 触发下载 |
| EVT\_DOWNLOAD\_PERCENT\_CHANGE | 下载进度变化 |
| EVT\_DOWNLOAD\_ERROR | 下载错误终止 |
| EVT\_DOWNLOAD\_DONE | 下载完成 |
| EVT\_INSTALLING | 正在安装 |
| EVT\_INSTALL\_SUCCESS | 安装成功 |
| EVT\_INSTALL\_ERROR | 安装失败 |
| EVT\_DOWNLOAD\_PAUSED | 下载暂停 |

javascript

```
updater.on('updateInfo', ({event, info}) => {
  console.log(`updateInfo ${event} ${JSON.stringify(info)}`)
  // event: GlobalEvent
  // info: UpdateInfo
  if (event == updater.EVT_DOWNLOAD_PERCENT_CHANGE) {
    console.log(`应用安装进度：${info.appid} ${info.downloadPercent}`)
  }
})
```

## 3.5 isReady [​](#_3-5-isready)

判断升级模块是否就绪。

注意：升级模块就绪前，调用 getUpdateInfo 会直接回调失败。

#### 参数 [​](#参数)

无

#### 返回值 [​](#返回值)

类型：bool

true：已就绪

false：未就绪

javascript

```
if (updater.isReady()) {
    console.log("Updater is ready")
} else {
    console.log("Updater is NOT ready")
}
```

# icon配置 [​](#icon配置)

![img](../../../_assets/image/updater-icon_065c6b4c.png)

目前支持用相对路径和绝对路径，在vue里面可通过pm.getPackageInfo去获取amr的安装路径去加载图片，打包的图片都在amr的安装路径下面。

Pager

[上一页pm-应用包管理](/jsapi/system/falcon/pm)

[下一页JSAPI - hello模块封装讲解](/jsapi/ext/hello)
