# 有道词典笔 X7 Pro · SDK 与逆向文档集（Finish）

> 目标设备：**X7 Pro**，RK3562 / 4×Cortex-A53 / aarch64 / Linux 5.10.160 / Buildroot 深度魔改 / Falcon + QuickJS / 936×280
> 全部结论来自真机逆向实测：serial `MFB1400010602289`，固件 otaVersion 4.34.0，app 版本 2.34.0，桌面包 4.34.0
> 官方未公开 SDK。这里的编译器、打包器、部署器、反编译器都是自建，并已在设备上跑通端到端。

---

## 目录

```
Finish/
├─ README.md               ← 本文件（总入口）
├─ sdk/                    ← 可运行的 SDK（Python + qjsc.exe）
│  ├─ README.md            命令速查、故障排查表
│  ├─ x7sdk/               config / qjs / amr / deploy / cli
│  ├─ tools/               qjsc.exe（QuickJS 2020-07-05）+ 反编译工具链
│  └─ templates/
│     ├─ hello/            最小可运行 app（计数器，真机验证）
│     └─ island/           灵动岛浮层（真机验证）
├─ docs/                   ← 10 篇文档 + 文档索引（约 440 KB）
│  ├─ README.md            文档地图
│  ├─ 01-system-overview.md
│  ├─ 02-package-format-and-install.md
│  ├─ 03-desktop-and-card-system.md
│  ├─ 04-jsapi-reference.md
│  ├─ 05-keys-power-and-display.md
│  ├─ 06-boot-animation.md
│  ├─ 07-native-hal-and-tools.md
│  ├─ 08-toolchain-and-workflow.md
│  ├─ 09-island-and-floating-window.md
│  ├─ 10-developer-guide.md
│  └─ scripts/install-boot-animation.sh
├─ artifacts/              ← 实测产物与证据截图（见 artifacts/README.md）
├─ device-reference/       ← 从本机采集的原始参考文件（只读资料）
└─ tools/make_boot_frames.py  开机动画帧生成/转换
```

## 五分钟跑通

```powershell
cd Finish\sdk
python -m x7sdk.cli toolchain                                  # 检查 qjsc 与反编译工具
python -m x7sdk.cli build templates\island -o ..\_out\island.amr
python -m x7sdk.cli install ..\_out\island.amr --start          # 装到设备并启动
python -m x7sdk.cli shot ..\_out\shot.png                       # 抓屏
python -m x7sdk.cli log -n 40                                   # 看 miniapp 日志
```

依赖：设备已 `adb` 连接且 `adb shell` 为 root；`adb.exe` 放在 `Finish/` 的任一上层目录或 PATH 里（SDK 会逐级向上查找）。Python 3.8+，无第三方包。

## 三条硬规则（写错就是全屏黑）

1. **页面模块的 default export 必须是 `class extends $falcon.Page`**，并在 `onLoad` 里 `this.setRootComponent(组件)`。只导出裸 Vue 组件 → 生命周期照跑、无任何报错、全屏黑。
2. **样式必须内联**。运行时不会把 `staticClass` 解析成组件 `style` 映射表（那是官方 .vue 编译期做的），手写 render 用类名 → `size(style)=0` → 黑底黑字。
3. **`.js` 必须预编译成 `.js.bin`**（QuickJS 2020-07-05 字节码，不带 CONFIG_BIGNUM），源码不进包；`.amr` 就是普通 ZIP，`cert` 只是 `{size,md5}` 完整性表，空 cert 可装可跑。

## 三条设备事实

1. 所有 app 跑在**同一个** `miniapp` 进程里；安装落点 `/userdisk/secondary/miniapp/data/mini_app/pkg/<appid>/{a,b}/`（A/B 双槽），已安装库唯一为 `/userdata/miniapp/data/mini_app/pkg/packages.json`。
2. 调试走 `miniapp_cli`（`/run/miniapp-dbg.socket`）；socket 挂掉时命令会**假成功（exit 0）**，必须核对输出。
3. 连续 kill `miniapp` 超过 5 次（间隔 <15s）会触发 `update_engine --misc=clear; reboot`（见 `device-reference/runDictPen`）。

## 已验证的成果（本机实测）

| 成果 | 证据 |
|---|---|
| 端到端工具链：写 JS → qjsc 编译 → 打包 → 安装 → 启动 → 截图 | `artifacts/island.amr`、`artifacts/hello.amr` |
| 灵动岛浮层：`<modal system="true">` 渲染、跨 app 悬浮、app 暂停后仍每秒刷新 | `artifacts/island1.png`、`ov1.png`、`t1.png`、`t2.png` |
| 黑屏根因定位（内联样式 vs 类名映射） | docs/10 §排错表、docs/09 |
| 可卸载示例包 | appid `8099000000000001`（Hello）、`8099000000000002`（Island） |

> 注：早期 `hello.png`（计数器界面）与 A/B 样式对照图 `h_mixed.png` 的原始文件已丢失，docs 中为历史证据引用；两者可用 `sdk/templates/hello` 随时重建。

## 文档怎么读

- 只有 10 分钟 → `docs/09`（灵动岛结论）+ `docs/10`（开发者指南）
- 要写 app → `docs/10` → `docs/04`（接口）→ `docs/02`（打包安装）
- 要改桌面/主题/卡片 → `docs/03`
- 要改开机动画 → `docs/06` + `tools/make_boot_frames.py` + `docs/scripts/install-boot-animation.sh`
- 要做系统级集成（灯、屏、音频、按键、守护进程）→ `docs/07`（HAL）+ `docs/05`（按键/电源/显示）

## 安全

所有改动都可回滚：改系统文件一律先备份再 `mount --bind`（`umount` 即还原）；`device-reference/` 里的 `init.d` 脚本、`runDictPen`、`cfg.json` 等是**只读副本**，用于对照分析，不要直接写回设备。危险操作清单见 `docs/01` 末尾。

---

*整理时间：2026-11-27。SDK 版本对应设备固件 4.34.0 / QuickJS 20200705。*
