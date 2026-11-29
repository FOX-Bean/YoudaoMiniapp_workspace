# sqlite-数据库 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/jsapi/system/file_crypto/sqlite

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

# sqlite-数据库 [​](#sqlite-数据库)

1. 概述

sqlite3数据库操作，执行sql语句，返回数据和执行结果

部分参考 node-sqlite3 接口 [https://github.com/TryGhost/node-sqlite3/wiki/API，比如](https://github.com/TryGhost/node-sqlite3/wiki/API%EF%BC%8C%E6%AF%94%E5%A6%82) all、run、bind等

qjs-sqlite3 接口 [https://github.com/ratboy666/qjs-sqlite3，比如](https://github.com/ratboy666/qjs-sqlite3%EF%BC%8C%E6%AF%94%E5%A6%82) step 等

# 2. 模块使用方式 [​](#_2-模块使用方式)

javascript

```
import sqlite3 from 'sqlite3'
```

# 3. 方法 [​](#_3-方法)

## 3.1 open() [​](#_3-1-open)

**参数**

- path 数据库路径

**返回值**

- Promise，成功返回0，错误返回错误信息

\*\*用法：\*\*打开一个数据库时调用

javascript

```
let db = new sqlite3.Database()
await db.open('tstSqlite3.db')
```

## 3.2 close() [​](#_3-2-close)

**参数**

- 无

**返回值**

- Promise，只有成功，返回"OK"表示关闭操作有效，"CLOSED"表示数据库已关闭

\*\*用法：\*\*关闭数据库

javascript

```
await db.close()
```

## 3.3 exec() [​](#_3-3-exec)

**参数**

- sql：待执行的sql语句

**返回值**

- Promise，成功返回0，错误返回错误信息

\*\*用法：\*\*执行sql语句

javascript

```
let sql = `CREATE TABLE IF NOT EXISTS tst_table(
      ID INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
      FILE_ID   TEXT    NOT NULL,
      DIR       TEXT    NOT NULL,
      NAME      TEXT    NOT NULL
);
`
await db.exec(sql)
```

## 3.4 prepare() [​](#_3-4-prepare)

**参数**

- sql：待编译的sql语句

**返回值**

- Promise，成功返回 Statement 对象，错误返回错误消息

\*\*用法：\*\*编译sql语句，生成 Statement 对象，供后续绑定参数或执行sql使用

javascript

```
let sql = `INSERT INTO tst_table (ID,FILE_ID,DIR,NAME) VALUES (?, ?, ?, ? );`
let st = await db.prepare(sql)
```

## 3.5 path [​](#_3-5-path)

**属性值**

**返回值**

- 当前数据库路径

\*\*用法：\*\*获取当前数据库路径

javascript

```
console.log(db.path)
```

## 3.6 Statement.columnNameList() [​](#_3-6-statement-columnnamelist)

**参数**

- 无

**返回值**

- Promise，返回string列表

\*\*用法：\*\*获取当前 Statement 的列名称列表

javascript

```
let columnNameList = await st.columnNameList()
```

## 3.7 Statement.bindParameterList() [​](#_3-7-statement-bindparameterlist)

**参数**

- 无

**返回值**

- Promise，返回string列表

\*\*用法：\*\*获取当前 Statement 绑定参数的名称列表

javascript

```
let bindParameterList = await st.bindParameterList()
```

## 3.8 Statement.bind() [​](#_3-8-statement-bind)

**参数**

- 支持几种入参：
  - 参数列表，用于绑定参数列表
  - 数组，用于绑定参数列表
  - 字典，用于绑定具名参数值

**返回值**

- Promise，返回string列表

\*\*用法：\*\*绑定参数值

javascript

```
let res
res = await st.bind(1, 'fid01', 'dir01', 'name01')
res = await st.bind({ ':fid': 'fid01' })
res = await st.bind(['fid01'])
```

## 3.9 Statement.step() [​](#_3-9-statement-step)

**参数**

- 无

**返回值**

- Promise
  - 如果是 select 语句返回行数据
  - 已完成所有执行时返回 null
  - 错误返回错误信息

\*\*用法：\*\*执行 Statement 对应的 sql，一般在bind参数值后调用

javascript

```
let res = await st.step()
```

## 3.10 Statement.run() [​](#_3-10-statement-run)

**参数**

- 无

**返回值**

- Promise，成功返回0，失败返回错误信息

\*\*用法：\*\*执行 Statement 对应的 sql，完成所有行的执行直到完成状态

javascript

```
let res = await st.run()
```

## 3.11 Statement.all() [​](#_3-11-statement-all)

**参数**

- 无

**返回值**

- Promise，成功返回所有select行数据（如果非select则返回空数组），错误返回错误信息

\*\*用法：\*\*执行 Statement 对应的 sql，直到完成状态，并返回所有行数据

javascript

```
let res = await st.all()
```

## 3.12 Statement.reset() [​](#_3-12-statement-reset)

**参数**

- 无

**返回值**

- Promise，成功返回0，错误返回错误信息

\*\*用法：\*\*重置 Statement 状态，使它变为可重新执行状态

javascript

```
let res = await st.reset()
```

## 3.13 Statement.clearBindings() [​](#_3-13-statement-clearbindings)

**参数**

- 无

**返回值**

- Promise，成功返回0，失败返回错误信息

\*\*用法：\*\*重置 Statement 绑定参数值，可以再次绑定新的值使用

javascript

```
let res = await st.clearBindings()
```

## 3.14 Statement.finalize() [​](#_3-14-statement-finalize)

**参数**

- 无

**返回值**

- Promise，成功返回0，重复释放返回“FINALIZED”，失败返回错误信息

\*\*用法：\*\*销毁 Statement，调用改 Statement 资源被释放，所有成员方法不能再次调用

> 注意finalize时需加 await，避免销毁时的内存占用问题

javascript

```
let res = await st.finalize()
```

Pager

[上一页storage-kv存储](/jsapi/system/file_crypto/storage-kv)

[下一页zip-压缩/解压](/jsapi/system/file_crypto/zip)
