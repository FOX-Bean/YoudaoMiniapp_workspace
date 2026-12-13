# 构建流程 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/practice/build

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

# 构建流程 [​](#构建流程)

一份完整产物由两部分组成：**原生扩展**（`.so`，C/C++ 编译）和**前端包**（`.amr`，页面与静态资源打包）。两条链路各自出包，最后合并进安装包。

## 构建链路 [​](#构建链路)

```
版本号检查 → 准备编译器 → CMake 编译原生扩展 → strip → 前端打包 → 复制到 dist/
```

| 阶段 | 做的事 | 失败表现 |
| --- | --- | --- |
| 版本号检查 | 比对前端 `package.json` 的 `version` 与「更新」页里写死的当前版本 | 两处不一致时，装完会一直提示有新版本 |
| 编译原生 | `cmake` + 交叉工具链，产出 `libjsapi_<name>.so` | 缺头文件/库，链接报 undefined symbol |
| strip | 去掉符号表，体积通常降到 1/3 | 未 strip 的包在低内存设备上启动更慢 |
| 前端打包 | 页面逐个编译，资源内联，产出 `.amr` | 页面未在 `app.json` 注册时**直接构建失败** |
| 汇总 | 复制到 `dist/` | — |

构建脚本

本节的脚本骨架可以下载：[build.sh](/downloads/build.sh)

它包含参数解析、版本号检查、工具链查找、strip、GLIBC 版本校验与产物汇总，工程里替换路径与包名即可。参数与书写约定见[开发格式规范](/practice/dev-standards)。

## 交叉编译 [​](#交叉编译)

需要两样东西：

1. **工具链**：buildroot 交叉工具链，解包到工程的 `toolchains/` 下，脚本取目录里第一个 `*gcc`；
2. **设备库与头文件**：设备上的 `libcurl`、`sqlite3` 等，通常由厂商随固件包提供，解包到工程的 `lib/`、`include/`。

两者的来源地址会因机型而异，CI 里通过配置读取（见[开发格式规范](/practice/dev-standards)）。

## 本机编译 [​](#本机编译)

当开发机与设备同架构（例如都是 aarch64）时，可以跳过交叉工具链：

bash

```
sudo apt install build-essential cmake libcurl4-openssl-dev libsqlite3-dev
./build.sh --native
```

好处是不用配工具链，坏处是**运行库版本对不上**。

### glibc / libstdc++ 兼容 [​](#glibc-libstdc-兼容)

开发机的 glibc、libstdc++ 通常比设备新，直接编出来的 `.so` 会引用设备上不存在的符号版本，加载时报：

```
version 'GLIBC_2.38' not found
```

常用三条对策：

| 做法 | 说明 |
| --- | --- |
| 静态链接 libstdc++/libgcc | `-static-libstdc++ -static-libgcc`，再用 `--exclude-libs,ALL` 隐藏符号，避免与宿主进程冲突 |
| 补 compat 实现 | 新 glibc 引入的符号（如 `__isoc23_strto*`）自己实现一份，编译进 `.so` |
| 出包后检查 | 用 `objdump` 列出 `.so` 需要的最高 GLIBC/GLIBCXX 版本，超过设备版本就报警 |

设备侧的版本这样查：

bash

```
/lib/libc.so.6 | head -1
strings /lib/libstdc++.so.6 | grep '^GLIBCXX_' | sort -V | tail -1
```

只解析依赖、不真正运行，验证 `.so` 能否被加载：

bash

```
/lib/ld-linux-aarch64.so.1 --list /tmp/libjsapi_demo.so
```

体积参考

静态链接 libstdc++ 的本机编译产物，strip 后约 1.5 MB；交叉编译通常更小。32 位设备需要 armv7 的开发机才能用本机编译。

## 产物验证清单 [​](#产物验证清单)

- [ ] `.so` 能被 `ld-linux --list` 解析
- [ ] 前端 `.amr` 里能看到新页面（未注册的页面不会被打包）
- [ ] 装到设备后冷启动一次，确认没有 `ReferenceError`（原生模块没加载时的典型表现是黑屏）
- [ ] 更新页显示的版本号与 `package.json` 一致

Pager

[上一页章节导览](/practice/)

[下一页开发格式规范](/practice/dev-standards)
