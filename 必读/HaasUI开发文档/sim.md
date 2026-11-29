# IoT小程序WASM演示

> 页面地址：https://docs.posc.net/sim/

---

## 模拟器没有启动

这个 WASM 演示依赖 `SharedArrayBuffer`，浏览器只在「跨源隔离」环境下才提供它，即服务端需下发 `Cross-Origin-Opener-Policy: same-origin` 与 `Cross-Origin-Embedder-Policy: require-corp`。

页面已经尝试用 Service Worker 补齐响应头，若仍停留在此提示：

1. 先点下面按钮刷新一次（Service Worker 首次注册后需要重新加载才生效）；  
2. 若是本地预览，请改用带 COOP/COEP 的预览脚本（`npm run docs:preview`）。

重新加载
