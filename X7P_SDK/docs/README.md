# 有道词典笔 X7 Pro · SDK 与逆向文档集

> 目标设备：X7 Pro（RK3562 / aarch64 / Linux 5.10.160 / Buildroot / Falcon+QuickJS / 936×280）
> 全部结论来自真机逆向实测：serial `MFB1400010602289`，固件 otaVersion 4.34.0。
> 官方未公开 SDK；这里的工具链（qjsc 编译器、打包器、部署器、反编译器）全部自建并已跑通。

---

## 快速开始（3 条命令）

```powershell
cd sdk
python -m x7sdk.cli build templates\island -o ..\_out\island.amr
python -m x7sdk.cli install ..\_out\island.amr --start
python -m x7sdk.cli shot ..\_out\shot.png
```

---

## 文档地图

| # | 文档 | 内容 | 规模 |
|---|---|---|---|
| 01 | [系统总览](01-system-overview.md) | 硬件、分区、启动链、运行时栈、进程、安全边界 | 12 KB |
| 02 | [包格式与安装](02-package-format-and-install.md) | .amr 结构、manifest schema、cert 非强制、安装/启动/卸载、A/B 双槽 | 73 KB |
| 03 | [桌面与卡片系统](03-desktop-and-card-system.md) | 桌面 app 结构、主题、卡片、图标排序、改样式方案 | 19 KB+ |
| 04 | [接口参考](04-jsapi-reference.md) | $falcon/$page/$npage、JSAPI 三层库、Manager 范式、Service、生命周期、API 清单 | 65 KB |
| 05 | [按键·电源·显示](05-keys-power-and-display.md) | 10 个 input 设备、电源键/Home 键链路、daemon 逐行、屏幕状态机与亮度映射 | 56 KB |
| 06 | [开机动画](06-boot-animation.md) | showBootLogoAnimation、22 帧 BGRA、三个 logo 优先级、时序、bind mount 替换 | 60 KB |
| 07 | [原生 HAL 与工具](07-native-hal-and-tools.md) | hal-* 全家桶（19 个）、设备节点、ydubus 32 个 topic、守护体系 | 85 KB |
| 08 | [工具链与工作流](08-toolchain-and-workflow.md) | qjsc 编译、.amr 打包、部署、调试、回滚 | 11 KB |
| 09 | [灵动岛与浮层](09-island-and-floating-window.md) | `<modal system="true">` 真机验证、后台刷新、四种常驻方案 | 11 KB |
| 10 | [开发者指南](10-developer-guide.md) | 从 0 到上桌面：代码、生命周期、12 条排错表、发布检查清单 | 11 KB |

## SDK 代码

```
sdk/
├─ x7sdk/          Python SDK：config / qjs / amr / deploy / cli
├─ tools/          qjsc.exe（zig 交叉编译）+ 反编译工具链（dumper/disasm/decompiler）
├─ templates/
│  ├─ hello/       最小可运行 app（计数器，已验证）
│  └─ island/      灵动岛浮层 demo（已验证，appid 8099000000000002）
└─ README.md       命令速查
```

## 三条硬规则（写错就黑屏）

1. 页面模块 default export 必须是 `class extends $falcon.Page`，并在 `onLoad` 里 `this.setRootComponent(组件)`。
2. 样式必须**内联**：运行时不会把 `staticClass` 解析成组件 `style` 映射表（`size(style)=0` → 全黑）。
3. `.js` 必须预编译成 `.js.bin`（QuickJS 2020-07-05 字节码，不带 bignum），源码不进包。

## 三条设备事实

1. 所有 app 跑在**同一个** `miniapp` 进程里；装到 `/userdisk/secondary/miniapp/data/mini_app/pkg/<appid>/{a,b}/`（A/B 双槽）。
2. 调试走 `miniapp_cli`（`/run/miniapp-dbg.socket`）；socket 挂了会**假成功（exit 0）**。
3. 连续 kill `miniapp` 超过 5 次（间隔 <15s）会触发 `update_engine --misc=clear; reboot`。

## 已验证的成果

| 成果 | 证据 |
|---|---|
| 端到端工具链（写 JS → 编译 → 打包 → 装 → 启动 → 截图） | `artifacts/island.amr` / `hello.amr` 可复现；早期截图 `hello.png` 原始文件已丢失，用 `sdk/templates/hello` 重建 |
| 灵动岛浮层（跨 app 悬浮、app 暂停后仍每秒刷新） | `../artifacts/island1.png`、`../artifacts/ov1.png`、`../artifacts/t1.png`、`../artifacts/t2.png` |
| 黑屏根因定位（内联样式） | A/B 对照图 `h_mixed.png` 原始文件已丢失；结论与复现步骤见 `10-developer-guide.md` 排错表 |
| 可卸载的示例 app | `8099000000000001`（Hello）、`8099000000000002`（Island） |

## 脚本

- `docs/scripts/install-boot-animation.sh` —— 用 bind mount 换开机动画（带备份/回滚）
- `tools/make_boot_frames.py` —— 生成/转换 936×288 BGRA 帧序列

---

*生成时间：2026-11-27。所有设备改动均可回滚，备份约定见 docs/08 §7。*
