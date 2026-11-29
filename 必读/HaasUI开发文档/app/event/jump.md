# 页面跳转 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/app/event/jump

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

# 页面跳转 [​](#页面跳转)

# 简介 [​](#简介)

页面/应用跳转相关api，主要封装在一个全局对象$falcon上

# $falcon [​](#falcon)

$falcon下的接口均为全局接口

## $falcon.navTo [​](#falcon-navto)

页面/应用跳转.跳转到应用内指定页面或者其他应用的指定页面

方法原型:`$falcon.navTo(target:String, options:Object)`

- target:需要跳转的页面名称或目标页面的uri.
- - **应用内跳转**：参数为 页面名称 .如:"index", "xxPage"
  - **应用间跳转**：参数为uri,如:"falcon://appid/index?param1=xxx".schema必须为falcon
  - **Category跳转**：参数同**应用间跳转**，如"falcon://{Category}/index?param1=xxx"，具体Category如何配置参考[local\_packages.json中的amr包配置](/system_env_compile/preset)（请确保配置Category的唯一性）
- options:页面参数,跳转到下一个页面所需要的参数.如果target为uri且带有参数,则会合并后传给下一个页面；参数格式为key/value字符串JSON格式
- - KV格式：如

javascript

```
$falcon.navTo("pageName", { data: "data1" });    //应用内页面跳转，pageName为应用页面名
$falcon.navTo("falcon://HOME/index");             //Category跳转，且指定index页面

$falcon.navTo("falcon://8180000000000020");      //不推荐通过appid进行，应用间跳转，默认跳转到index页面
$falcon.navTo("falcon://8180000000000020/index"); //不推荐通过appid进行，应用间跳转，且指定index页面

// 新页面page.js在onLoad生命周期中接收参数
onLoad(options) {
}
```

## $falcon.closeApp [​](#falcon-closeapp)

在应用不需要继续存活时退出应用

方法原型:`$falcon.closeApp()`

## $falcon.closePageByName [​](#falcon-closepagebyname)

根据页面名称关闭页面

方法原型:`$falcon.closePageByName(pageName:String)`

参数说明:

pageName:页面名称.页面名称可通过对应页面实例的$pageName属性获取

## $falcon.closePageById [​](#falcon-closepagebyid)

根据页面id关闭页面

方法原型:`$falcon.closePageById(pageId:String)`

参数说明:

pageId:页面id.页面id可通过对应页面实例的$pageId属性获取

# App [​](#app)

App的方法不是全局,是应用对应的App类实例化后的方法.该实例可通过`$falcon.$app`属性获取

## app.finish [​](#app-finish)

退出当前应用.

方法原型:`app.finish()`

javascript

```
$falcon.$app.finish();	// 可以通过$falcon全局对象获取当前应用App对象的实例
```

# Page [​](#page)

Page的方法不是全局的,只在页面生命周期内以及页面的根组件和子组件中可访问.

组件中可通过在组件中`this.$page` 或者 `$falcon.getPage(component:Component)`获取当前页面的引用。page 实例中存放的对象如下：

| **属性** | **类型** | **说明** |
| --- | --- | --- |
| $falcon | Object | 全局$falcon引用 |
| $root | Object | 页面根组件引用 |
| $pageName | String | 页面名称 |
| $pageId | String | 页面id |
| loadOptions | Object | 页面首次启动时的参数(注1) |
| newOptions | Object | 页面重新启动时的参数(注1) |
| setRootComponent | function | 设置根组件 |
| loadOptions | Object | 页面首次启动时的参数 |
| newOptions | Object | 页面重复打开时的参数(只保留最后一次打开参数) |
| finish | function | 关闭当前页面 |
| $animation | Object | 页面动画模块(jsapi扩展,只支持容器中使用) |
| $dom | Object | 页面节点信息模块(jsapi扩展,只支持容器中使用) |

javascript

```
// 使用方式例如
  methods: {
    onShow() {
      console.log('loadOptions: ', this.$page.loadOptions)
      console.log('newOptions: ', this.$page.newOptions)
      this.page_loadOptions = this.$page.loadOptions
      this.page_newOptions = this.$page.newOptions
    }
  }
```

## page.setRootComponent [​](#page-setrootcomponent)

设置页面的根组件.每个页面都需要对应一个根组件.此方法在页面的onLoad生命周期中调用.

方法原型:`page.setRootComponent(component:Component)`

参数说明:

component:Vue组件对象

javascript

```
import IndexComponent from './index.vue';

class PageIndex extends $falcon.Page {
  onLoad(options) {
    super.onLoad(options);
    this.setRootComponent(IndexComponent);
  }
}
export default PageIndex;
```

## page.finish [​](#page-finish)

关闭当前页面

方法原型:`page.finish()`

# 关键字 [​](#关键字)

页面跳转、路由

Pager

[上一页通用组件事件](/app/event/common)

[下一页全局事件](/app/event/global)
