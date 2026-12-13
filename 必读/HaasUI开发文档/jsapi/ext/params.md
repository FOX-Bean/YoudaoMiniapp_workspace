# JSAPI - 入参和解析 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/jsapi/ext/params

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

# JSAPI - 入参和解析 [​](#jsapi-入参和解析)

JS 入参方式

接口入参方式分两种：

- 参数列表：类似C函数，列表参数，例如 testMethod(arg0, arg1, arg2,...)；
- - 偏简单的接口传递方案，参数固定，但如果后期参数要修改，则需要改动代码
- 字典参数（有名参数）：例如 testMethod({arg0: "val0", arg1: "val1", ...})；
- - options方案且方便扩展，类似C/C++结构体

字典参数可参考 Node.js 的参数定义文档：

例如 fs.readFile：<https://nodejs.org/api/fs.html#fspromisesreadfilepath-options>

接口定义为：fsPromises.readFile(path[, options])

对于字典参数，JS有一种简略的写法：字面量对象，例如

let arg0 = "val0"

let arg1 = "val1"

testMethod({arg0, arg1})

上面等价于

testMethod({"arg0": arg0, "arg1": arg1})

## C++解析方式 [​](#c-解析方式)

1. JQFunctionInfo 一般用 JQTypes.h 中的 JQString JQObject 等等辅助方法从JS变量解析到C++类型。
2. JQAsyncInfo 就非常简单，会事先将 JS 入参变量序列化成类似json对象的Bson类型（支持binary），操作方式与JSON一致

### 第一种，参数列表 [​](#第一种-参数列表)

1. JQAsyncInfo 解析方式

cpp

```
// 假如 js 写法
let arg0 = "some string";
let arg1 = 100;
let arg2 = true;
testMethodAsync(arg0, arg1, arg2);
// C++ 解析方法
void testMethodAsync(JQAsyncInfo &info)
{
	// 因为是异步调用，因此参数已经序列化成与JS变量无关的Bson结构，通过 info[] 下标的方式获取
    std::string arg0 = info[0].string_value();
    int arg1 = info[1].int_value();
    bool arg2 = info[2].bool_value();

    // 更多参数类型获取方式可以查看 bson.h
}
```

1. JQFunctionInfo 解析方式

cpp

```
// 假如 js 写法
let arg0 = "some string";
let arg1 = 100;
let arg2 = true;
testMethod(arg0, arg1, arg2)

// C++ 解析，方法 1
void testMethod(JQFunctionInfo &info)
{
	JSContext *ctx;  // js 运行环境
    std::string arg0 = JQString(ctx, info[0]).getString();  // 从JS变量中解析出字符串
    int arg1 = JQNumber(ctx, info[1]).getInt32();  // 从JS变量中解析出int32
    bool arg2 = JQBool(ctx, info[2]).getBool();  // 从JS变量中解析出 bool

    // 更多解析辅助方式，可以参考 JQTypes.h
}
// C++ 解析，方法2
// 可以看到async获取方式是非常简单的，因此同步方法这里也提供了对应形式，但是效率会略低点
void testMethod(JQFunctionInfo &info)
{
    // 下面这句会将JS入参序列化成与JS无关的 Bson 结构，然后用法与async一致
    JQParamsHolder params = info.toParamsHolder();
    std::string arg0 = params[0].string_value();
    int arg1 = params[1].int_value();
    bool arg2 = params[2].bool_value();
}
```

### 第二种，字典参数 [​](#第二种-字典参数)

1. JQAsyncInfo 解析方式

cpp

```
// 假如 js 写法
let path = "/some/path"
let arg0 = "some string";
let arg1 = 100;
let arg2 = true;
testMethodAsync(path, {arg0, arg1, arg2});
// C++ 解析方式
void testMethodAsync(JQAsyncInfo &info)
{
	// 因为是异步调用，因此参数已经序列化成与JS变量无关的Bson结构，通过 info[] 下标的方式获取
    std::string path = info[0].string_value();
    Bson::object opts = info[1].object_items();
    std::string arg0 = opts["arg0"].string_value();
    int arg1 = opts["arg1"].int_value();
    bool arg2 = opts["arg2"].bool_value();

    // 更多参数类型获取方式可以查看 bson.h
}
```

1. JQFunctionInfo 解析方式

cpp

```
// 假如 js 写法
let path = "/some/path"
let arg0 = "some string";
let arg1 = 100;
let arg2 = true;
testMethod(path, {arg0, arg1, arg2})

// C++ 解析，方法 1
void testMethod(JQFunctionInfo &info)
{
	JSContext *ctx;  // js 运行环境
    std::string path = JQString(ctx, info[0]).getString();

    JQObject opts(ctx, info[1]);  // JS的第二个参数是一个object
    std::string arg0 = opts.getString("arg0");
    int arg1 = opts.getInt32("arg1");
    bool arg2 = opts.getBool("arg2");

    // 更多解析辅助方式，可以参考 JQTypes.h
}
// C++ 解析，方法2
// 可以看到async获取方式是非常简单的，因此同步方法这里也提供了对应形式，但是效率会略低点
void testMethod(JQFunctionInfo &info)
{
    // 下面这句会将JS入参序列化成与JS无关的 Bson 结构，然后用法与async一致
    JQParamsHolder params = info.toParamsHolder();
    std::string path = params[0].string_value();
    Bson::object opts = params[1].object_items();  // JS 的第二个参数是object
    std::string arg0 = opts["arg0"].string_value();
    int arg1 = opts["arg1"].int_value();
    bool arg2 = opts["arg2"].bool_value();

    // 更多参数类型获取方式可以查看 bson.h
}
```

### 其他使用方法列举： [​](#其他使用方法列举)

1. 判断参数类型
2. 1. JQTypes 辅助方法：JQObject(ctx, info[0]).isObject()
   2. Bson 方法：params[0].is\_object()

其他复杂类型待列举，主要是 Object、Array，可以对应查看 JQTypes.h bson.h

Pager

[上一页JSAPI - hello模块封装讲解](/jsapi/ext/hello)

[下一页JSAPI-如何编译](/jsapi/ext/compile)
