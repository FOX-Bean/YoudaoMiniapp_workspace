# FileSystem（文件与目录） | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/practice/jsapi/filesystem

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

# FileSystem：文件与目录操作 [​](#filesystem-文件与目录操作)

直接调用系统调用，不经过 shell 解析——所以文件名里有空格、引号、`;` 都不会有问题，**外部输入可以安全地当文件名用**。

可下载

[JSFileSystem.cpp](/examples/native/filesystem/JSFileSystem.cpp)[JSFileSystem.hpp](/examples/native/filesystem/JSFileSystem.hpp)[fileSort.ts](/examples/ui/utils/fileSort.ts)

## 使用场景 [​](#使用场景)

只在**应用自己需要存文件**时使用：保存导出内容、缓存下载的包、读写用户选择的文件、给编辑器落盘。

不要拿它做系统维护类操作（改系统配置、动其他应用的目录、遍历分区），那属于越界能力。

## 可访问范围 [​](#可访问范围)

硬约束：只允许操作 userdisk 分区

文件管理能力必须限制在用户数据分区（`/userdisk`）内：

- 任何路径先做**规范化**（解析 `..`、去掉重复 `/`、解析符号链接）再判断前缀；
- 规范化后不在 `/userdisk` 之下的，一律拒绝，返回明确错误；
- 不允许通过符号链接跳出范围（`/userdisk/link → /system` 这种情况必须拦掉）。

### 保留目录必须隐藏 [​](#保留目录必须隐藏)

`/userdisk` 下存在一个**保留目录**（下称 `skip_re`），存放框架自身的数据。对它的处理是三件事，缺一不可：

| 要求 | 做法 |
| --- | --- |
| 列表中不可见 | `list()` 的结果里过滤掉名字等于 `skip_re` 的项 |
| 不可直接访问 | 路径规范化后等于或以 `/userdisk/skip_re/` 开头时，直接拒绝 |
| 不可间接访问 | 禁止通过上级目录枚举、符号链接、复制/移动到它内部 |

ts

```
const RESERVED = 'skip_re';

function inUserdisk(p: string): boolean {
  return p === '/userdisk' || p.startsWith('/userdisk/');
}

function isReserved(p: string): boolean {
  return p === `/userdisk/${RESERVED}` || p.startsWith(`/userdisk/${RESERVED}/`);
}

// list 之后过滤
const visible = rows.filter((r) => r.name !== RESERVED);
```

为什么必须隐藏而不是「只读」

保留目录里有框架的运行时数据，即使只读暴露也会泄露设备与用户信息；暴露路径本身还会诱导用户尝试修改。**隐藏 + 拒绝**是唯一稳妥的做法。

## 方法 [​](#方法)

所有方法返回 `Promise`，失败时 reject，`message` 形如 `"list: No such file or directory"`。

| 方法 | 返回 | 说明 |
| --- | --- | --- |
| `list(path)` | `FileStat[]` | 列目录，目录在前，按名称排序（不区分大小写） |
| `stat(path)` | `FileStat` | 单个文件信息；符号链接返回链接本身信息 |
| `exists(path)` | `boolean` | 是否存在（断链也算存在） |
| `read(path, maxBytes?, raw?)` | `string` | 读文本，见下 |
| `write(path, content)` | `true` | 原子写，见下 |
| `mkdir(path, recursive = true)` | `true` | 建目录 |
| `touch(path)` | `true` | 不存在则创建，存在则更新 mtime |
| `rename(src, dest)` | `true` | 重命名，仅同一文件系统内 |
| `copy(src, dest)` | `true` | 复制文件或整个目录，保留权限位与符号链接 |
| `move(src, dest)` | `true` | 移动，可跨文件系统 |
| `remove(path, recursive = false)` | `true` | 删除；删目录必须 `recursive = true` |

ts

```
interface FileStat {
  name: string;        // 文件名
  path: string;        // 完整路径
  nav_path: string;    // 目录时为解析链接后的真实路径
  is_dir: boolean;     // list 中会跟随链接判断
  size: number;        // 字节
  mtime: number;       // Unix 秒
  permissions: string; // 如 "drwxr-xr-x"
}
```

## read [​](#read)

- 默认最多 1 MB，超出报 `read: file too large`，用 `maxBytes` 调；
- 默认检测二进制（含 `\0` 或控制字符超 30% 即判定），是二进制时报 `read: binary file`；
- `raw = true` 跳过检测；
- `/proc`、`/sys` 下文件 size 显示为 0，`read` 会一直读到 EOF。

## write [​](#write)

写入是**原子**的：先写同目录临时文件 → `fsync` → `rename` 覆盖目标。写到一半出错或掉电，原文件保持不变。

- 目标是符号链接时写入链接指向的文件，链接本身保留；
- 已存在的文件保留原权限位，新文件为 `0644`；
- 目标目录不可写或不是普通文件时，退回直接写入；
- `content` 是字符串，**不能写二进制**，复制二进制请用 `copy`。

## copy / move 的边界 [​](#copy-move-的边界)

- 目标在源目录内部（如 `/a` → `/a/b`）直接报错，防无限递归（判断时解析链接）；
- `move` 先试 `rename`，只有跨文件系统（`EXDEV`）才退回「复制后删源」，其它错误直接报，不去复制；
- 中途失败**不回滚**，已完成部分保留。

## 并发 [​](#并发)

`list`、`read`、`write`、`copy`、`move`、`remove` 在独立线程执行；同时发多个 `list` 时返回顺序不确定，界面要丢弃过期结果：

ts

```
const token = ++this.listToken;
const rows = await FileSystem.list(path);
if (token !== this.listToken) return;
```

Pager

[上一页通用约定](/practice/jsapi/)

[下一页Database（SQLite）](/practice/jsapi/database)
