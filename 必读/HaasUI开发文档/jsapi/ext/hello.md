# JSAPI - hello模块封装讲解 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/jsapi/ext/hello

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

# JSAPI - hello模块封装讲解 [​](#jsapi-hello模块封装讲解)

模块功能

hello是 JSAPI的开发案例，向用户演示最常用的三种调用模式，以及常用的入参出参C++用法：

1. **同步调用**（JS线程同步调用C++方法）
2. **异步调用**（调度到非JS线程调度C++方法）
3. **消息publish**（在任意时间和位置通过C++向JS发送相关消息数据）

## 同步调用 [​](#同步调用)

函数原型为 void functionName(JQFunctionInfo &info)

**例子中写法：**

cpp

```
// 简单同步接口
void joinPath(JQFunctionInfo &info);
```

**注册方式：**

cpp

```
tpl->SetProtoMethod("joinPath", &JSFoo::joinPath);
```

**线程调度：**

JSFoo::joinPath 被调度时在JS线程，因此不可以做阻塞操作，例如磁盘、网络IO等，不然会阻塞JS和卡UI

**入参和出参：**

入参：通过 info[0] 获取 JSValue 格式的参数，详细可以看《JSAPI - 入参和解析》

出参：通过 info.GetReturnValue().Set(result) 形式，可以返回原子类型，int bool string 等等，或者返回一个 JSValue

cpp

```
void JSFoo::joinPath(JQFunctionInfo &info)
{
    JSContext *ctx = info.GetContext();
    std::vector<std::string> slices;

    for (unsigned idx=0; idx < info.Length(); idx++) {
        slices.push_back(JQString(ctx, info[idx]).getString());
    }

    info.GetReturnValue().Set(JQuick::pathjoin(slices));
}
```

**JS使用方法：**

cpp

```
import {foo} from 'hello'

foo.joinPath('root', 'works', 'project')
console.log(`pathJoin result ${path}`)
```

## 异步调用 [​](#异步调用)

函数原型为 void functionName(JQAsyncInfo &info)

**例子中写法：**

cpp

```
// 文件异步接口
void readFile(JQAsyncInfo &info);
```

**注册方式：**

cpp

```
    tpl->SetProtoMethodPromise("readFile", &JSFoo::readFile);
```

**线程调度：**

JSFoo::readFile 被调度时在非JS线程，因此可以做一些阻塞操作，例如读写文件，不会影响JS线程和UI相关

**入参和出参：**

入参：通过 info[0] 获取 Bson 格式的参数，详细可以看《JSAPI - 入参和解析》

出参：

1. 正常返回值用 info.post(Bson result) 形式
2. 错误返回时用 info.postError("some error %d", errorCode) 形式

cpp

```
void JSFoo::readFile(JQAsyncInfo &info)
{
    std::string path = info[0].string_value();
    LOGD("JSFoo::readFile path: %s", path.c_str());
    // read file from disk
    std::string content = "abcd1234";
    info.post(content);
}
```

**JS使用方法：**

cpp

```
import {foo} from 'hello'

    async testReadFile() {
      const content = await foo.readFile('/some/path/of/file')
      console.log(`readFile result ${content}`)
    }
```

## 消息publish [​](#消息publish)

**例子中写法：**

1. 继承于 JQPublishObject

cpp

```
class JSFooWifi: public JQPublishObject {
...
};
```

**注册方式：**

注意在最后需要写一句 JSFooWifi::InitTpl(tpl) 给类型初始化 on off 方法

cpp

```
    JQFunctionTemplateRef tpl = JQFunctionTemplate::New(env, "fooWifi");

    // 设定 C++ 对象工厂函数
    tpl->InstanceTemplate()->setObjectCreator([]() {
      return new JSFooWifi();
    });
    tpl->SetProtoMethodPromise("scanWifi", &JSFooWifi::scanWifi);
    JSFooWifi::InitTpl(tpl);
```

**线程调度：**

在某些方法中（可以是JS线程或非JS线程），直接调用 JQPublishObject::publish 函数，会将该数据发送到JS空间，调用on方法注册的某些topic的回调中。

**入参出参：**

出参原型：void publis(string topic, Bson bson)

这里我们以一种类 JSON 的格式 Bson 来传递C++数据，该数据会自动转换成 JS 变量，并抛送到 JS 对应的监听函数中去，用法示例：

cpp

```
    void scanWifi(JQAsyncInfo &info)
    {
        // 模拟通知 JS 空间扫描结果
        Bson::array result;
        result.push_back("ssid0");
        result.push_back("ssid1");
        result.push_back("ssid2");
        publish("scan_result", result);
        // 异步接口必须回调
        info.post(0);
    }
```

**JS使用方法：**

注意fooWifi.off 可以立即解除数据监听，入参为 fooWifi.on 函数的返回值（token）

原型分别为：

- int on(string topic, function callback) -> 返回 token
- void off(int token)

cpp

```
import {fooWifi} from 'hello'

    testScanWifi() {
      fooWifi.on('scan_result', (res) => {
        console.log(`got scan_result ${JSON.stringify(res)}`)
      })
      fooWifi.scanWifi()
    },
```

## 其他 [​](#其他)

### JS模块定义 [​](#js模块定义)

#### 单例方式 [​](#单例方式)

目前推荐以类的形式导出，C++如下：

cpp

```
    JQFunctionTemplateRef tpl = JQFunctionTemplate::New(env, "foo");

    // 设定 C++ 对象工厂函数
    tpl->InstanceTemplate()->setObjectCreator([]() {
      return new JSFoo();
    });

    tpl->SetProtoMethod("joinPath", &JSFoo::joinPath);
    tpl->SetProtoMethodPromise("readFile", &JSFoo::readFile);
    tpl->SetProtoMethodPromise("requestHttp", &JSFoo::requestHttp);

    // 导出该类的一个实例
	env->setModuleExport("foo", tpl->CallConstructor());
```

**JS中调用方式**

1. 导出该类的一个实例用法：

cpp

```
import {foo} from 'hello'
foo.joinPath('some', 'path')
```

C++如下

#### new 对象方式 [​](#new-对象方式)

参考C++

cpp

```
JQFunctionTemplateRef tpl = JQFunctionTemplate::New(env, "foo");

// 设定 C++ 对象工厂函数
tpl->InstanceTemplate()->setObjectCreator([]() {
    return new JSFoo();
});

tpl->SetProtoMethod("joinPath", &JSFoo::joinPath);
tpl->SetProtoMethodPromise("readFile", &JSFoo::readFile);
tpl->SetProtoMethodPromise("requestHttp", &JSFoo::requestHttp);

// 导出该类原型
env->setModuleExport("foo", tpl->GetFunction());
```

**JS中调用方式**

javascript

```
import {foo} from 'hello'
var tt = new foo();
tt.on('scan_result', (res) => {
        console.log(`got scan_result ${JSON.stringify(res)}`)
      })
```

Pager

[上一页updater-应用升级](/jsapi/system/falcon/updater)

[下一页JSAPI - 入参和解析](/jsapi/ext/params)
