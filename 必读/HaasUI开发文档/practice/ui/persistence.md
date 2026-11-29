# 持久化与内存态 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/practice/ui/persistence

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

# 持久化与内存态 [​](#持久化与内存态)

「状态放哪」决定了很多体验问题：切页面回来是不是还在原位置、冷启动会不会闪一下、并发写会不会丢数据。这一篇按**生命周期**分三层。

可下载

[kvStore.ts](/examples/ui/utils/kvStore.ts)[foldPersistence.ts](/examples/ui/utils/foldPersistence.ts)

## 三层状态 [​](#三层状态)

| 层 | 生命周期 | 适合 | 实现 |
| --- | --- | --- | --- |
| 内存（模块级变量） | 进程存活期间 | 当前页签、滚动位置、临时缓存 | 变量 |
| 全局（`globalThis`） | 进程存活期间，跨页面 | 语言、登录态、跨页面缓存 | `globalThis.__xxx` |
| 持久（键值文件 / 数据库） | 跨启动 | 设置、语言选择、折叠状态 | 文件 / SQLite |

模块级变量不跨页面

每个页面是独立 bundle，模块作用域的变量每页各有一份。想让 A 页写、B 页读，必须挂到 `globalThis` 上，否则永远是 `undefined`。

## 键值存储 [​](#键值存储)

一行一个 `key=value` 的文本文件，适合几十条以内的配置。

| 接口 | 说明 |
| --- | --- |
| `kvGet(key)` | 读一个值，不存在返回空串 |
| `kvGetAll()` | 全量读成 `Map`，一次 IO |
| `kvSet(key, value)` | 写一个值 |

三条实现要求（都是踩过坑才加的）：

1. **原子写**：写临时文件 → `fsync` → `rename`，避免掉电留下半个文件；
2. **写队列**：并发调用 `kvSet` 时串行化，否则后写的会覆盖前写的；
3. **文件位置**：放在应用自己的数据目录下，不要放公共目录（会被别的应用改，也容易在升级时丢）。

ts

```
// 一次性读完，之后读内存
const all = await kvGetAll();
const locale = all.get('i18n.locale') ?? 'zh-cn';
```

### 旧路径迁移 [​](#旧路径迁移)

早期版本可能把文件放在公共目录。升级后要做一次性迁移：新位置存在就以新位置为准、删掉旧的；不存在则 `rename` 过去（同一分区内是原子操作）。

## 折叠状态：读一次，缓存在内存 [​](#折叠状态-读一次-缓存在内存)

十几个可折叠分组，如果每个都单独读一次存储，就是十几次 IO，首屏明显变慢。

做法：

1. 页面挂载时 `kvGetAll()` 一次，把 `<key>_fold` 收进模块级缓存；
2. `data()` 直接用缓存初始化，**首帧就是正确状态**；
3. 之后每次 toggle 只更新缓存 + 异步写回，不再读。

这样避免「先渲染默认态、再跳变到真实态」的闪烁。

## 什么时候只用内存 [​](#什么时候只用内存)

- 当前页签索引、展开的菜单、列表滚动位置——重启后不需要恢复；
- 搜索结果、临时筛选条件——数据源变了就失效；
- 表单校验状态。

判断标准：**数据丢失后用户会不会觉得别扭**。不会就别存，少一次 IO 少一个不一致的源头。

## 与数据库的分工 [​](#与数据库的分工)

| 需求 | 选 |
| --- | --- |
| 十几个开关 | 键值文件 |
| 需要 `WHERE` / 排序 / 分页 | SQLite（见 [Database](/practice/jsapi/database)） |
| 结构化但只有一条记录 | 键值文件，存 JSON 字符串 |
| 高频写（每秒多次） | 先聚合，再落盘 |

## 清单 [​](#清单)

- [ ] 持久化数据的键名有统一前缀（`i18n.locale`、`settings.fold.xxx`），避免撞名
- [ ] 所有写入走原子写 + 写队列
- [ ] 读的时候有默认值，文件损坏/缺失时不崩
- [ ] 迁移逻辑只跑一次，且可重复执行不产生副作用

Pager

[上一页悬浮标签栏](/practice/ui/floating-dock)

[下一页页面与模块自适应](/practice/ui/adaptive)
