# 全局&应用对象 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/app/global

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

# **全局&应用对象** [​](#全局-应用对象)

### 全局对象($falcon) [​](#全局对象-falcon)

全局唯一暴露对象:$falcon.该对象上挂载全局信息,应用信息,应用基类,接口,事件相关内容. 每个应用拥有一个独立的$falcon实例.应用中任意位置可访问$falcon对象.该实例下挂载的对象和方法

| 属性 |  | 类型 | 说明 |
| --- | --- | --- | --- |
| 应用基类 | App | Object | 应用基类 |
| Page | Object | 页面基类 |  |
| 应用全局 | env | Object | 当前的全局环境信息 |
| $app | Object | 当前应用的app.js实例. |  |

- [全局事件见文档](/app/event/global)
- [页面跳转见文档](/app/event/jump)

### 应用对象($app) [​](#应用对象-app)

应用对象存放于工程src目录下的app.js中,继承$falcon.App.应用启动时框架会初始化出一个App实例.该实例可通过$falcon.$app访问.实例存放的对象和基类方法

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| $meta | Object | 应用meta信息引用 |
| launchOptions | Object | 应用启动参数 |
| $falcon | Object | 当前应用的$falcon对象引用 |

##### $app下的方法说明 [​](#app下的方法说明)

$app方法可在任意能够获取app对象的位置使用(页面或组件中)

##### app.finish() [​](#app-finish)

关闭当前应用

### 页面对象($page) [​](#页面对象-page)

页面对象由app-meta.js中的pages属性定义.每个pages属性对应一个页面.在页面启动时由框架实例化. 组件中可通过在组件中this.$page 或者 $falcon.getPage(component:Component)获取当前页面的引用. 实例中存放的对象如下

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| $root | Object | 页面根组件引用 |
| $pageName | String | 页面名称 |
| $pageId | String | 页面id |
| loadOptions | Object | 页面首次启动时的参数(\***注1**) |
| newOptions | Object | 页面重新启动时的参数(\***注1**，只保留最后一次打开参数) |
| setRootComponent | function | 设置根组件 |
| $animation | Object | 页面动画模块(jsapi扩展,只支持容器中使用) |
| $dom | Object | 页面节点信息模块(jsapi扩展,只支持容器中使用) |

- \***注1**：页面首次启动参数为onLoad生命周期回调时获取的参数.页面重新启动参数为onNewOptions生命周期回调时获取的参数

##### page.setRootComponent(component) [​](#page-setrootcomponent-component)

设置页面的根组件.每个页面都需要对应一个根组件.此方法在页面的onLoad生命周期中调用.

- component:Vue组件对象

##### page.finish() [​](#page-finish)

关闭当前页面

### 四.组件对象 [​](#四-组件对象)

每个页面都有一个根组件(Vue Component),根组件与页面绑定,是页面渲染的基础,页面中通过$page.$root可获取到根组件. 所有组件(包括根组件及所有子组件)中包含以下对象

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| $app | Object | 当前应用实例 |
| $page | Object | 组件所在页面实例 |
| $falcon | Object | 当前应用的$falcon对象引用 |

### 五. 其他全局变量 [​](#五-其他全局变量)

| 全局变量名 | 类型 | 说明 |
| --- | --- | --- |
| $workspace | string | 当前应用的安装目录 |
| $dataDir | string | 当前应用数据目录 |
| $appid | string | 当前应用的appid |

$workspace 可用于读取assets时拼接路径使用，比如应用根目录的assets目录会被打包到amr中，assets中的sound.mp3文件可以按照如下方法获得路径：

javascript

```
const soundMp3 = `${$workspace}/assets/sound.mp3`
```

$dataDir 在存储应用私有数据时使用，例如按照如下方法获得app私有存储路径：

```
const savePath = `${$dataDir}/downloads/tmp.txt`
```

Pager

[上一页应用生命周期](/app/life)

[下一页系统输入法调用](/app/keyboard)
