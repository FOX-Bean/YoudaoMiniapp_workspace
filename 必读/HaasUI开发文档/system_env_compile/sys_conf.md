# 系统配置说明 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/system_env_compile/sys_conf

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

# 系统配置说明 [​](#系统配置说明)

配置文件cfg.json位于/etc/miniapp/resources目录下，可根据需要，对功能进行配置。

| 可配置项 | 子属性 | 默认值 |
| --- | --- | --- |
| screen | "width": 屏幕分辨率宽度，单位px "height": 屏幕分辨率高度，单位px "xoffset": 屏幕跟fb的x偏移，单位px "yoffset": 屏幕跟fb的y偏移，单位px "dbuffer": 是否尝试启用双buffer "tp\_xoffset": 触屏的坐标x偏移 "tp\_yoffset": 触屏的坐标y偏移 "direction": fb顺时针旋转的方向，有0度、90度、180度和270度() "fps\_max": 最大刷新帧率 | "width": fb\_width "height": fb\_height "xoffset": 0 "yoffset": 0 "dbuffer": false "tp\_xoffset": 0 "tp\_yoffset": 0 "direction": 0 "fps\_max": 60 |
| device | "fb": 帧缓冲 "tp": 触屏 "mouse": 鼠标 "draw\_cursor" ：是否开启触摸光标显示（ ） | "fb": "/dev/fb0", "tp": "/dev/input/event0", "mouse": "" "draw\_cursor" : false |
| debugger(Linux) | "enable": 是否启用调试功能 "port\_devtool": devtool调试端口 "port\_httpd": httpd调试端口 | "enable": false "port\_devtool": 9307 "port\_httpd": 5556 |
| crash\_report(Linux) | "enable": 是否启用功能 "output": 输出栈回溯的文件目录 | "enable": false "output": "/data/miniapp/data/crash\_report" |
| linksdk | "one\_device\_one\_secret": 一机一密 "one\_type\_one\_secret\_pre\_registration": 一型一密预注册 "one\_type\_one\_secret\_no\_pre\_registration": 一型一密非预注册 | "one\_device\_one\_secret": false "one\_type\_one\_secret\_pre\_registration": false "one\_type\_one\_secret\_no\_pre\_registration": false |
| filemanager | "max\_cache\_size": 磁盘缓存大小 "big\_file\_size"：大文件大小，文件大小超过此大小后下载操作会做特殊处理 | "max\_cache\_size": 4194304, "big\_file\_size": 524288 |
| imageloader | "image\_cache\_size": 内存中的图片缓存大小 | "image\_cache\_size": 4194304 |

json

```
{
    "screen": {
        "width": 800,
        "height": 480,
        "xoffset": 0,
        "yoffset": 0
        "direction": 0,
        "fps_max": 60
    },
    "device": {
        "fb": "/dev/fb0",
        "tp": "/dev/input/event0",
        "mouse": ""
    },
    "debugger": {
        "enable": true,
        "port_devtool": 9307,
        "port_httpd": 5556
    },
    "linksdk": {
        "one_device_one_secret": false,
        "one_type_one_secret_pre_registration": false,
        "one_type_one_secret_no_pre_registration": true
    },
    "filemanager": {
        "max_cache_size": 4194304,
        "big_file_size": 524288
    },
    "imageloader": {
        "image_cache_size": 4194304
    }
}
```

Pager

[上一页monkey测试](/debug/test/monkey)

[下一页不同系统适配要求](/system_env_compile/ui_fit)
