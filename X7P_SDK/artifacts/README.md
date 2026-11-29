# artifacts · 实测产物与证据截图

| 文件 | 大小 | 说明 |
|---|---|---|
| `hello.amr` | 5927 B | 最小可运行 app 包（appid 8099000000000001）。内联样式版，装到设备上渲染正常（深色界面 + 绿色"点我 +1"按钮）。可直接 `x7sdk.cli install`。 |
| `island.amr` | 5772 B | 灵动岛 demo 包（appid 8099000000000002）。顶部居中黑色胶囊 = `<modal system="true" cancelable="false">` 浮层。 |
| `island1.png` | 18300 B | 灵动岛浮层在本 app 前台时的截图（936×280）。胶囊内：绿点 + "灵动岛 demo" + 时间。证明 modal 浮层渲染成功。 |
| `ov1.png` | 7455 B | 切换到查词翻译 app（8080252464522508）后截图：胶囊**仍浮在新页面之上**。证明浮层跨 app 存活（日志同时记录 `PageLifecycle->onStop` 与 `appPaused`）。 |
| `t1.png` | 9484 B | 后台计时序列第 1 帧，胶囊时钟 **20:05:40**。此时 app 已是 paused 状态。 |
| `t2.png` | 10001 B | 同一序列第 2 帧，时钟 **20:05:46**。证明 app 退到后台后 JS 定时器仍在跑、浮层仍在刷新。 |

## 复现方式

```powershell
cd sdk
python -m x7sdk.cli install ..\artifacts\island.amr --start
python -m x7sdk.cli shot ..\_out\repro.png
```

需要先确认设备亮屏（`python -m x7sdk.cli screen on`），否则抓到的是黑图。截图前 SDK 会删除设备上的旧 `/tmp/x7cap.png` 并校验文件变化，避免拿到过期截图。

## 注意

- 这两个包是验证载体，可随时 `python -m x7sdk.cli uninstall 8099000000000002` 卸载。
- 返回桌面（Launcher 8080222437664451）时 app 会被 `onDestroy`，浮层随之消失——这是引擎行为，不是 bug。四种常驻方案见 `docs/09` §6。
