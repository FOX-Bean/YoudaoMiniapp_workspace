# PStore License SDK | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/pstore/README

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

# PStore License SDK [​](#pstore-license-sdk)

> **版本：0.1.0-beta.4（zip / 本地 package 交付）**
>
> 笔上跑的是 `libjsapi_pstore_license.so`（模块名 `pstore_license`）。 本目录提供 CLI `pstore-license-sdk` 与底层脚本：拷 `.so`、（付费）注入守卫、（付费）签 manifest、核对密钥。 manifest 签名钥与离线 token 签发钥已分开：zip 只带 manifest 私钥，token 私钥只留服务器。

## 文档怎么读 [​](#文档怎么读)

| 文件 | 职责 |
| --- | --- |
| **[GUIDE.md](/pstore/GUIDE)** | **上手**：线性流程，照做一遍就能出包；含真机验证与排错表 |
| **[SPEC.md](/pstore/SPEC)** | **协议 / 威胁模型**：冲突时以它为准 |
| **本文** | 入口、免费/付费对照、**脚本命令表** |
| [CHANGELOG.md](/pstore/CHANGELOG) | 版本记录 |
| [keys/README.md](/pstore/keys/README) | 密钥文件说明 |
| 后端 `pstore-backend/SECURITY.md` | 服务端算法与部署配套 |

第一次接入 → 先看 **GUIDE**。查「某个脚本干什么 / 参数」→ 看下面命令表。查协议细节 → SPEC。

## 免费 vs 付费（同一颗 `.so`） [​](#免费-vs-付费-同一颗-so)

|  | 免费 | 付费 |
| --- | --- | --- |
| 目的 | `checkUpdate` 查商店有没有新版本 | 未开通 / 改包不能跑 |
| 调用 | 自己写 `checkUpdate(appid)` | `inject.js` 注入 `checkLicense`（默认再 `checkUpdate`） |
| `isPaid: true` | 不写 | 写 |
| `inject.js` / `sign-manifest.js` | **不跑** | **必跑**（签名必须在出包之后） |
| 包内 `.so` | **要** | **要** |
| 本地私钥 | 不用 | `manifest-private.pem` |

付费模板：`_lab/license-test/`（`package.json` 里有 `_build-order`）。

---

## 脚本命令表 [​](#脚本命令表)

统一入口（推荐）：

bash

```
# 在应用目录，或末尾跟 <app>
npx pstore-license-sdk setup
npx pstore-license-sdk inject [--check] [<app>]
npx pstore-license-sdk libs [--check|--force] [<app>]
npx pstore-license-sdk preflight [<app>]
npx pstore-license-sdk sign [<app>]          # 付费，出包之后
npx pstore-license-sdk check-keys [--strict]
npx pstore-license-sdk gen-keys
```

没装 CLI 时等价直跑：`node <SDK>/bin/pstore-license-sdk.js <命令> …`  
 （在 SDK 目录 `npm link` 或 `npm i` 本目录后，即可用上面的 `npx pstore-license-sdk`。）

没有 `*.js.tpl`：旧纯 JS 守卫模板已废弃；页面守卫由 `inject` 写入，运行时是 `.so`。

### 目录 [​](#目录)

```
sdk/
├── bin/                 # CLI：pstore-license-sdk
├── scripts/             # 日常出包：inject / libs / sign / …
├── tools/               # 维护：make-zip / fetch-artifacts / sync-sign / build-so
├── test/                # node:test
├── prebuilt/ keys/ src/
├── profiles.json package.json VERSION
├── README.md GUIDE.md SPEC.md CHANGELOG.md
└── _archive/            # 旧纯 JS 守卫存档（不构建、不进 zip）
```

`<SDK>` = 你拿到的 PStore License SDK 目录；`<app>` = 应用目录。下面等价于 CLI 调到的底层脚本（均在 `scripts/` 或 `tools/`）。

### 日常出包（第三方应用） [​](#日常出包-第三方应用)

| 命令 | 谁用 | 做什么 |
| --- | --- | --- |
| `… setup` / `scripts/patch-toolchain.js` | 免费+付费，每台机一次 | 放行 `require('pstore_license')` |
| `… libs` / `scripts/package-libs.js` | 免费+付费，出包前 | 按 `licenseProfiles` 拷 prebuilt `.so` |
| `… preflight` / `scripts/preflight.js` | 免费+付费，出包前 | 一次跑 inject/libs/toolchain/amr 检查 |
| `… inject` / `scripts/inject.js` | **仅付费** | 每页注入守卫 |
| `… sign` / `scripts/sign-manifest.js` | **仅付费**，**出包后** | 签 manifest 并写回 `.amr` |
| `… obfuscate` / `scripts/obfuscate.js` | 可选 | JS 混淆（`pstore.obfuscate`） |
| `aiot-cli -q -p` / `npx …` / `node <dictpen>/apps/aiot.js -q -p` | 出包 | 生成 `.amr` |

硬顺序：

1. **`.so` 必须在出包前拷好**（否则包里没有 `libs/`，`require` 失败）。
2. **签名必须在出包后**（`sign-manifest` 读 `.falcon_/` 里的 `.js.bin`）。

### 密钥与 `.so` 产物 [​](#密钥与-so-产物)

| 命令 | 做什么 |
| --- | --- |
| `… gen-keys` / `scripts/gen-keys.js` | 生成 / 迁移 manifest+token 钥，写 `signing_key.h` |
| `… check-keys` / `scripts/check-keys.js` | 头文件 / pem / prebuilt `.so` 公钥是否成对 |
| `… check-keys --strict` | 缺 prebuilt 的 profile 也失败 |
| `bash sdk/tools/build-so.sh [profile]` | 交叉编译（要 WSL/工具链；一般用 prebuilt） |
| `node sdk/tools/fetch-artifacts.js` | 从 CI 拉三个 ABI 的 `.so` 进 `prebuilt/` |

### 仓库维护（一般不用碰） [​](#仓库维护-一般不用碰)

| 命令 | 做什么 |
| --- | --- |
| `node sdk/tools/sync-sign.js [--check]` | 同步 `sdk/src/sign.js` → 商店 `src/res/sign.js` |
| `node sdk/tools/make-zip.js` | 打 SDK zip 交付包 |
| `npm run test:sdk`（仓库根） | `sdk/test/` 下 node:test |

机型表：`sdk/profiles.json`（`package-libs` / `build-so` / `fetch-artifacts` 同一份）。当前交付默认有 prebuilt 的：`aarch64-glibc-y02_1`、`arm-glibc-s61`、`arm-uclibc-a6p`。

---

## 别跟商店自己的补丁搞混 [​](#别跟商店自己的补丁搞混)

|  | SDK `scripts/patch-toolchain.js` | 商店根目录 `npm run patch:toolchain` |
| --- | --- | --- |
| 放行谁 | **`pstore_license`** | **`bridge`**（外加一批 Vue/compiler 修复） |
| 谁跑 | 接 SDK 的第三方应用 | 只构建 **PStore 商店本体** |
| 能否互相代替 | **不能** | **不能** |

第三方应用（免费或付费）一律跑 **SDK 这份**。商店自己构建不替代你应用的 `setup`。

商店本体构建仍走根目录 `package.json`（`build` / `build:prod` / `test:sdk` 等），它不是付费应用，但会签 manifest 保留桌面 `appName` / `icon`。细节见 GUIDE，不要把商店脚本抄进第三方应用。

---

## 最短路径 [​](#最短路径)

bash

```
# 每台开发机一次
npx pstore-license-sdk setup

# 免费：每次出包
npx pstore-license-sdk libs <app>
npx pstore-license-sdk preflight <app>
aiot-cli -q -p

# 付费：每次出包（签名在最后）
npx pstore-license-sdk gen-keys
npx pstore-license-sdk check-keys
npx pstore-license-sdk inject <app>
npx pstore-license-sdk libs <app>
npx pstore-license-sdk preflight <app>
aiot-cli -q -p
npx pstore-license-sdk sign <app>
```

完整步骤、reason 表、真机日志：全部在 **[GUIDE.md](/pstore/GUIDE)**。

Pager

[上一页应用更新](/system_env_compile/update)

[下一页上手教程（免费 + 付费）](/pstore/GUIDE)
