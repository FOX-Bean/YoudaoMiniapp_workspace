# 开发格式规范 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/practice/dev-standards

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

# 开发格式规范 [​](#开发格式规范)

约定优先于配置。下面这些规则是踩过坑之后固化下来的，改之前先想清楚为什么有它。

配套文件

下面三个文件是可直接落地的模板，点右侧按钮下载后放到工程对应位置即可：

[build.sh](/downloads/build.sh)[devices.cfg.json](/downloads/devices.cfg.json)[build.yml](/downloads/build.yml)

站内路径是 `/downloads/<文件名>`，仓库内实际位于 `docs/public/downloads/`； 克隆下来后可以直接 `cp docs/public/downloads/build.sh tools/build.sh` 使用。

## 目录约定 [​](#目录约定)

```
project/
├── native/                 # 原生扩展
│   ├── src/<Module>/       # 一个模块一个目录，含 JSxxx.cpp 与业务实现
│   ├── include/            # 设备侧依赖头文件
│   ├── lib/                # 设备侧依赖库
│   ├── toolchains/         # 交叉工具链（不进版本库）
│   └── CMakeLists.txt
├── ui/                     # 前端
│   ├── src/pages/<Page>/   # 页面三件套：<Page>.ts / .vue / .less
│   ├── src/components/     # 复用组件
│   ├── src/utils/          # 工具模块
│   ├── src/i18n/           # 语言包与核心模块
│   └── app.json            # 页面注册表（漏了就不打包）
├── tools/                  # 构建与安装脚本
├── docs/                   # 文档（与代码同仓）
└── .github/
    ├── workflows/build.yml
    └── devices/cfg.json    # 机型 → 工具链/固件包地址
```

## 构建脚本规范 [​](#构建脚本规范)

一个入口脚本 `tools/build.sh`，只做一件事：把「检查 → 编译 → 打包 → 汇总」串起来。参数保持稳定：

| 参数 | 作用 |
| --- | --- |
| `-a, --auto` | 版本号不一致时自动回写前端版本常量 |
| `-c, --check-only` | 只检查版本号，不构建 |
| `-n, --native` | 用本机 gcc/g++，不走交叉工具链 |
| `-f, --force` | 版本号不一致也继续构建 |
| `-v, --verbose` | 打印每条编译命令 |
| `-h, --help` | 用法 |

约定：

- **脚本自己找工具链**：扫描 `toolchains/` 下第一个 `*gcc`，不写死路径；工具链命名特殊时用环境变量覆盖匹配模式。
- **只在必要时用环境变量**：设备 glibc/GLIBCXX 版本这类「因机型而异」的值用 `TARGET_GLIBC` / `TARGET_GLIBCXX` 传入，并给默认值。
- **不吞错误**：编译失败立即退出，不生成半成品；`dist/` 只在全部成功后清理并重建。
- **可重复**：同一份源码在任何机器上产出一致的文件集合（时间戳类字段除外）。

## CI 规范（GitHub Actions） [​](#ci-规范-github-actions)

工作流 `build.yml`，**手动触发**，参数是一个机型名或 `all`：

yaml

```
on:
  workflow_dispatch:
    inputs:
      device:
        type: choice
        options: [all, deviceA, deviceB]   # 下拉项必须写在 workflow 里
```

两步走：

1. `setup` job 读 `devices/cfg.json`，按所选机型生成矩阵（`jq` 拼 JSON，输出到 `GITHUB_OUTPUT`）；
2. `build` job 按矩阵并行，一个机型失败不影响其它机型。

| 约定 | 理由 |
| --- | --- |
| 每个机型一个独立 job | 工具链互相隔离，失败可单独重跑 |
| 产物命名 `<机型>-amr-files-<构建号>` | 构建号来自 `github.run_number`，可追溯 |
| artifact 保留期短（1 天） | 二进制体积大，仓库不长期留存 |
| 新增机型只改两处 | `cfg.json` 加一项 + workflow 的 `options` 加一行 |
| 工具链/固件包用 URL 下载 | 不进版本库，避免仓库膨胀 |

`cfg.json` 的每一项至少包含：

| 字段 | 说明 |
| --- | --- |
| `name` | 展示名，用于 job 名称 |
| `toolchain_url` | 工具链压缩包地址（解包到 `toolchains/`） |
| `versioninfo_url` | 设备库与头文件压缩包地址 |
| `gcc_pattern` | 可选，工具链里 gcc 不在默认命名时使用 |

## 提交与文档规范 [​](#提交与文档规范)

- 一个功能一个 commit，直接进主分支；提交信息写「做了什么 + 为什么」。
- 新增原生模块时，同一次提交里必须带：模块源码、类型声明、`docs/practice/jsapi/<module>.md`、索引里的一行。
- 新增页面时，同一次提交里必须带：页面三件套、`app.json` 注册、语言包两侧同名键。
- 踩到的新坑写进对应文档的「注意事项」，不写在 commit message 里等别人考古。
- 文档与代码同仓，文档里引用的路径必须是真实存在的路径。

Pager

[上一页构建流程](/practice/build)

[下一页新功能接入清单](/practice/feature-checklist)
