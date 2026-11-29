# 系统输入法调用 | 有道词典笔OS开发文档

> 页面地址：https://docs.posc.net/app/keyboard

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

# 系统输入法调用 [​](#系统输入法调用)

设备上没有浏览器的 `<input>`，文本输入要靠系统输入法。调用方式是通过 `global` 模块发起一次**输入会话**，用 UUID 标识，输入结束后通过事件把结果回传。

## 整体模型 [​](#整体模型)

```
startTextEdit(config) ──► 返回 uuid
        │
        ▼
   用户输入 / 取消
        │
        ▼
textEditFinished 事件 ──► (uuid, jsonData)
        │
        ▼
   校验 uuid → 解析 json → 处理结果 → closeTextEdit(uuid)
```

三个要点：

1. **每次会话一个 UUID**，回调里必须核对，否则会串到别的输入框；
2. **只处理 `editConfirmed === true`** 的结果，取消不该覆盖原值；
3. **不能在回调内部直接 `closeTextEdit`**，先处理结果、再关闭，否则可能闪退。

## 导入模块 [​](#导入模块)

ts

```
import globalModule from 'global';

const gm = new globalModule.Global();
```

建议再包一层 `getGlobalModule()`，避免每个页面重复 new，也方便做能力检测：

ts

```
let cached: any = null;

export function getGlobalModule() {
  if (!cached) cached = new globalModule.Global();
  return cached;
}
```

## 接口 [​](#接口)

| 方法 | 说明 | 返回值 |
| --- | --- | --- |
| `gm.startTextEdit(config)` | 启动输入法 | `string`：本次会话的 UUID |
| `gm.textEditFinished.on(handler)` | 注册结果监听 | — |
| `gm.textEditFinished.off(handler)` | 移除监听 | — |
| `gm.closeTextEdit(uuid)` | 关闭输入法 | — |

## 标准调用流程 [​](#标准调用流程)

### 1. 组件挂载时注册监听 [​](#_1-组件挂载时注册监听)

ts

```
mounted() {
  this.editFinished = (uuid: string, jsonData: string) => {
    if (uuid !== this.inputTaskUuid) return;      // 不是本次会话，忽略
    try {
      const result = JSON.parse(jsonData);
      if (result.editConfirmed) this.applyText(result.text);
    } catch (e) {
      console.log('parse error:', e);
    }
  };
  getGlobalModule().textEditFinished?.on(this.editFinished);
}
```

### 2. 打开输入法 [​](#_2-打开输入法)

ts

```
openKeyboard() {
  const gm = getGlobalModule();
  this.inputTaskUuid = gm.startTextEdit(JSON.stringify({
    text: this.inputText,
    placeholder: '请输入内容',
    autofocus: true,
    maxlength: 100,
    inputType: 'ZhCNPreferred',
    enterButtonText: '确认',
  }));
}
```

配置项必须是 **JSON 字符串**，不是对象。

### 3. 处理结果并关闭 [​](#_3-处理结果并关闭)

ts

```
applyText(text: string) {
  const gm = getGlobalModule();
  this.inputText = (text || '').replace(/\n/g, '');   // 单行场景去掉换行

  if (this.inputTaskUuid) gm.closeTextEdit(this.inputTaskUuid);
  this.inputTaskUuid = '';
}
```

### 4. 销毁时兜底清理 [​](#_4-销毁时兜底清理)

ts

```
beforeDestroy() {
  const gm = getGlobalModule();
  if (this.inputTaskUuid) gm.closeTextEdit(this.inputTaskUuid);
  this.inputTaskUuid = '';
  if (this.editFinished) gm.textEditFinished?.off(this.editFinished);
}
```

用户没点确认就退出页面时，会话还开着，必须在这里关掉。

## 配置参数 [​](#配置参数)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `text` | `string` | 初始文本 |
| `placeholder` | `string` | 占位提示 |
| `placeholderColor` | `string` | 占位文本颜色 |
| `autofocus` | `boolean` | 是否自动聚焦 |
| `maxlength` | `number` | 最大长度，`-1` 为不限制 |
| `showCursor` | `boolean` | 是否显示光标 |
| `cursorColor` | `string` | 光标颜色 |
| `cursorSize` | `number` | 光标宽度 |
| `confirmButtonDisabledOnTextEmpty` | `boolean` | 空文本时禁用确认按钮 |
| `inputType` | `string` | 键盘类型，见下表 |
| `multiLinesEditVisible` | `boolean` | 是否允许多行 |
| `capsLockSwitchOn` | `boolean` | 大写锁定 |
| `enterButtonText` | `string` | 确认按钮文案 |

### inputType 取值 [​](#inputtype-取值)

| 值 | 键盘 |
| --- | --- |
| `ZhCNPreferred` | 中文优先 |
| `ZhCNOnly` | 仅中文 |
| `EnUSPreferred` | 英文优先 |
| `EnUSOnly` | 仅英文 |
| `SymbolsPreferred` | 符号键盘 |
| `Number` | 数字键盘 |

怎么选

- 搜索框、文件名：`ZhCNPreferred`（中英混合输入）；
- 密码、Wi-Fi PSK：`EnUSOnly` + `capsLockSwitchOn`；
- 端口、数量：`Number`；
- 只输符号（如正则、路径片段）：`SymbolsPreferred`。

## 回调数据 [​](#回调数据)

json

```
{
  "editConfirmed": true,
  "text": "用户输入的文本",
  "cursorIndex": 5
}
```

| 字段 | 说明 |
| --- | --- |
| `editConfirmed` | `true` 为确认，`false` 为取消或中断 |
| `text` | 输入内容，多行模式下含 `\n` |
| `cursorIndex` | 光标位置 |

## 典型坑 [​](#典型坑)

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| 点「完成」后闪退 | 在回调内部调用了 `closeTextEdit` | 先把结果抛给业务方法，在业务方法里关闭 |
| 输入法弹不出来 | `startTextEdit` 传了对象而不是 JSON 字符串 | `JSON.stringify(config)` |
| 回调不触发 | 监听器没注册，或注册晚于打开 | 在 `mounted` 里注册 |
| 结果串到别的输入框 | 没校验 UUID | 回调第一行判断 `uuid === this.inputTaskUuid` |
| 取消后内容被清空 | 没判断 `editConfirmed` | 只在 `true` 时赋值 |
| 退出页面后键盘还挂着 | 没在 `beforeDestroy` 里关闭 | 销毁时兜底 `closeTextEdit` |

顺序不能反

`closeTextEdit` 会销毁输入法会话，回调栈还没退完就销毁，系统侧会访问已释放的对象——表现就是闪退。正确顺序是：**解析 → 更新数据 → 关闭会话**。

## 与页面其它输入的配合 [​](#与页面其它输入的配合)

- 同一页面同时存在多个可输入区域时，给每个区域独立保存 UUID，不要共用一个字段；
- 打开新键盘前先关掉旧的（`if (this.inputTaskUuid) closeTextEdit(...)`），否则两层键盘叠加；
- 输入法弹出会遮挡下半屏，打开前把目标输入框滚到可视区上方。

## 完整示例 [​](#完整示例)

ts

```
import { getGlobalModule } from '../../utils/keyboard';

export default {
  data() {
    return {
      inputTaskUuid: '',
      editFinished: null as ((uuid: string, json: string) => void) | null,
      inputText: '',
    };
  },

  mounted() {
    this.editFinished = (uuid: string, json: string) => {
      if (uuid !== this.inputTaskUuid) return;
      try {
        const result = JSON.parse(json);
        if (result.editConfirmed) this.applyText(result.text);
      } catch (e) {
        console.log('parse error:', e);
      }
    };
    getGlobalModule().textEditFinished?.on(this.editFinished);
  },

  beforeDestroy() {
    const gm = getGlobalModule();
    if (this.inputTaskUuid) gm.closeTextEdit(this.inputTaskUuid);
    this.inputTaskUuid = '';
    if (this.editFinished) gm.textEditFinished?.off(this.editFinished);
  },

  methods: {
    openKeyboard() {
      const gm = getGlobalModule();
      this.inputTaskUuid = gm.startTextEdit(
        JSON.stringify({
          text: this.inputText,
          placeholder: '请输入',
          placeholderColor: '#878A99',
          autofocus: true,
          maxlength: 100,
          showCursor: true,
          cursorColor: '#FF683D',
          cursorSize: 3,
          confirmButtonDisabledOnTextEmpty: true,
          inputType: 'ZhCNPreferred',
          multiLinesEditVisible: true,
          capsLockSwitchOn: false,
          enterButtonText: '确认',
        })
      );
    },

    applyText(text: string) {
      const gm = getGlobalModule();
      this.inputText = (text || '').replace(/\n/g, '');
      if (this.inputTaskUuid) gm.closeTextEdit(this.inputTaskUuid);
      this.inputTaskUuid = '';
    },
  },
};
```

Pager

[上一页全局&应用对象](/app/global)

[下一页前端基础组件](/app/ui/base)
