# 从 JSAPI 到页面 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/practice/tutorial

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

# 从 JSAPI 到页面 [​](#从-jsapi-到页面)

四个真实案例，从原生层一直写到界面。每一节都可以单独看，也可以按顺序当作一条完整链路。

## 先了解：框架的限制 [​](#先了解-框架的限制)

页面跑在设备的原生渲染器里，不是浏览器。写代码前记住四条：

| 限制 | 影响 |
| --- | --- |
| 没有 DOM API | 不能 `document.querySelector`，测量尺寸靠 `$falcon.env` |
| 每个页面独立 bundle | 模块级变量不跨页面共享，共享状态放 `globalThis` |
| 只允许一种 vue 导入 | `import { defineComponent } from 'vue'`，其它写法构建会挂 |
| 样式是 CSS 子集 | 没有 `position: sticky`、`backdrop-filter` 这类能力 |

## 案例一：机型判断 [​](#案例一-机型判断)

目标：读设备树得到型号字符串 → 原生方法导出 → 工具函数映射成产品名 → 页面显示。

### 1. 数据从哪来 [​](#_1-数据从哪来)

设备树里 `compatible` 字段通常带厂商与型号，是最稳定的来源（比 `/proc/cpuinfo` 可靠）：

```
/proc/device-tree/compatible  →  vendor,chip-soc\0vendor,board-v1\0...
```

### 2. C++ 读取与解析 [​](#_2-c-读取与解析)

cpp

```
// 简化示意：读文件 + 按 \0 切分 + 取第一个匹配前缀的串
std::string readCompatible() {
    std::ifstream f("/proc/device-tree/compatible", std::ios::binary);
    std::string raw((std::istreambuf_iterator<char>(f)), {});
    return raw;   // 含 \0 分隔
}
```

### 3. 先单独测 C++ 逻辑 [​](#_3-先单独测-c-逻辑)

**别急着接 JS**。写一个 `main()` 把解析结果打到 stdout，用本机编译跑一遍。这一步能省掉后面一半的调试时间——因为一旦黑屏，你无法区分是 C++ 错、JSAPI 注册错，还是页面写错。

### 4. 导出成 JSAPI [​](#_4-导出成-jsapi)

cpp

```
// 同步方法就够了：读设备树是毫秒级
static JQValue DeviceModel(JSContext *ctx, JQValueConst this_val, int argc, JQValueConst *argv) {
    std::string model = detectModel();
    return JS_NewString(ctx, model.c_str());
}
```

### 5. TypeScript 侧映射 [​](#_5-typescript-侧映射)

C++ 只回原始字符串，产品名映射放前端，改起来不用重新编译 `.so`：

ts

```
const MODEL_MAP: Record<string, string> = {
  'board-a': '机型 A',
  'board-b': '机型 B',
};

export function productName(raw: string): string {
  for (const key of Object.keys(MODEL_MAP)) {
    if (raw.includes(key)) return MODEL_MAP[key];
  }
  return '未知机型';
}
```

### 6. 页面显示 [​](#_6-页面显示)

ts

```
data() {
  return { modelName: '' };
},
mounted() {
  this.modelName = productName(Native.System.deviceModel());
},
```

为什么映射放前端

机型表会随新硬件不断增长。放前端时新增一行即可；放原生层则每次都要重新编译、重新打包、重新装机。

## 案例二：折叠栏 [​](#案例二-折叠栏)

纯前端功能：可展开/收起的设置分组，状态要记住。

### 1. 用 mixin 生成状态与方法 [​](#_1-用-mixin-生成状态与方法)

十几个分组，不可能手写十几套 `xxxFold` + `toggleXxxFold`。写一个工厂：

ts

```
export function createFoldMixin(defaults: Record<string, boolean>) {
  const data: Record<string, boolean> = {};
  const methods: Record<string, Function> = {};

  for (const key of Object.keys(defaults)) {
    data[`${key}Fold`] = defaults[key];
    methods[`toggle${cap(key)}Fold`] = function (this: any) {
      this[`${key}Fold`] = !this[`${key}Fold`];
      save(`${key}_fold`, this[`${key}Fold`] ? '1' : '0');
    };
  }
  return { data: () => data, methods };
}
```

### 2. 持久化：一次读完，缓存在内存 [​](#_2-持久化-一次读完-缓存在内存)

每个开关单独读一次存储，十几个分组就是十几次 IO。正确做法是**挂载时一次性读完**，缓存到模块级对象；再次进入页面时 `data()` 直接用缓存，首帧就是正确状态，不会「先默认态再跳变」。

### 3. 动画：展开与收起不对称 [​](#_3-动画-展开与收起不对称)

- 展开：内容立刻插入 DOM，同时跑「高度从 0 到 auto + 淡入」的动画；
- 收起：**先播动画**，动画结束的回调里再把内容移除。

如果收起时立刻移除，动画没有东西可播，表现为瞬间消失。

### 4. 箭头回弹 [​](#_4-箭头回弹)

用 CSS `transform: rotate()` 做箭头翻转时，如果同时改了容器高度并带 transition，箭头会跟着容器被挤压变形。解法是把箭头放在**不参与高度变化的绝对定位层**里。

## 案例三：数据存储怎么选 [​](#案例三-数据存储怎么选)

三种选择，按数据特征挑：

| 方案 | 适合 | 不适合 |
| --- | --- | --- |
| SQLite | 结构化、要查询、行数多（历史记录、词条） | 只有几个配置项 |
| 键值文件 | 少量配置、开关、语言、折叠状态 | 并发写多、需要事务 |
| 模块级变量 | 进程内临时状态（当前页签、滚动位置） | 需要跨页面、跨启动 |

ts

```
// 键值：一行一个 key=value，读全量到 Map 里
const all = await kvGetAll();
const locale = all.get('i18n.locale') ?? 'zh-cn';

// SQLite：有查询需求时
await Database.open(dbPath);
const rows = await Database.query(`SELECT ... WHERE word = ${esc(input)} LIMIT 10`);
```

拼接 SQL 必须转义

`query` 不支持参数绑定。字符串值一律走转义函数，否则引号就能把语句结构打乱。

## 案例四：用 div 画存储圆环 [​](#案例四-用-div-画存储圆环)

没有 SVG、没有 canvas 图形 API 时，圆环也能用纯 CSS 拼出来。

### 1. 取数据 [​](#_1-取数据)

ts

```
// 优先用原生接口读分区用量，不要为了拿两个数字去执行外部命令
const { total, free } = await System.storageUsage('/userdisk');
const used = total - free;
```

> `storageUsage` 是原生层提供的 statfs 封装（示意名）。为读一个数字执行 `df` 属于用 shell 代替系统调用，既慢又多一个注入面。

### 2. 思路：扇形拼圆 [​](#_2-思路-扇形拼圆)

- 整圆用两层 `border-radius: 50%` 的圆叠加：底层是轨道色，上层是进度色；
- 进度用**两个半圆**拼：`0–180°` 一个半圆旋转，`180–360°` 再旋转第二个；
- 超过 50% 时，第二个半圆才露出来。

### 3. 几何尺寸 [​](#_3-几何尺寸)

所有尺寸按 `scale = 页面宽 / 设计宽` 等比缩放，设计稿按 960×266 出。这样换分辨率不用改样式。

### 4. 生成分段 [​](#_4-生成分段)

ts

```
const percent = Math.min(100, Math.round(used / total * 100));
const deg = percent * 3.6;          // 0–360
const showSecondHalf = percent > 50;
```

### 5. 模板 [​](#_5-模板)

html

```
<view class="ring">
  <view class="ring-track"></view>
  <view class="ring-half ring-half-1" :style="half1Style"></view>
  <view v-if="showSecondHalf" class="ring-half ring-half-2" :style="half2Style"></view>
  <text class="ring-text">{{ percent }}%</text>
</view>
```

## 附：新增一个 JSAPI 方法的清单 [​](#附-新增一个-jsapi-方法的清单)

1. 原生模块里加实现（先单独测通）；
2. 注册方法（同步/异步按是否阻塞选）；
3. 补类型声明；
4. 页面调用；
5. 更新 `docs/practice/jsapi/` 对应页面；
6. 重新构建、装机、冷启动验证。

Pager

[上一页多语言（i18n）接入](/practice/i18n)

[下一页通用约定](/practice/jsapi/)
