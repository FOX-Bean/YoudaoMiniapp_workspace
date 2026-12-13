# .amr编译指导(X7Pro为示例设备)

##### APPLinux 是 <项目名> ，可自定义，本文以 APPLiux 为项目名为例

### 编译教程以虚拟机为例（也可以WSL2，总之是Linux就行）

——————————————————————————————————————————————————————————

### 声明：把 APPLinux 拷入虚拟机，再把 aarch64--glibc--stable-2022.08-1.ta 这个压缩包务必单独扔进虚拟机再放入 APPLinux 文件夹中。
	 完成后会有一大堆缓存文件（不要【试图把这些搬回 Windows 为以后再搬回 Linux 复用】，否则后续可能会出错，原因基本上是软连接丢失）
	 不过你要是在 Linux 改代码重新运行 buildf.sh，那这些缓存依赖是可复用的，这些文件不跨系统可一直复用。


##### 适用系统：Ubuntu 20.04 / 22.04 / 24.04（x86-64）

## 如果你的 Ubuntu 安装了编译所需工具：

	### 一键编译指令（复制此命令到 Ubuntu 终端）：

	cd ~/APPLinux
	sed -i 's/\r$//' buildf.sh
	bash buildf.sh

	### 说明：

	在 Windows 把项目编辑好，拷到 Ubuntu的 ~/APPLinux/，目录结构应该是：

	  ~/APPLinux/
	  ├── buildf.sh
	  ├── aarch64--glibc--stable-2022.08-1.ta （把这个压缩包务必单独扔进虚拟机再放入 APPLinux 文件夹根目录中！！！！！！！！！）
	  ├── jsapi/
	  ├── ui/
	  └── ...

#### 如果编译成功，下次无需放aarch64压缩包，可重新复用解压的工具链


### 如果是 Ubuntu 新电脑，必须在 Ubuntu 终端里执行一次：

  	sudo apt update
  	sudo apt install -y cmake make gcc g++ nodejs npm wget bzip2
  	sudo npm install -g pnpm@10.12.4 --unsafe-perm=true

	验证：

  	node -v      # 需要 >= 18
  	pnpm -v      # 需要 = 10.12.4

	然后

	cd ~/APPLinux
	sed -i 's/\r$//' buildf.sh
	bash buildf.sh

	buildf.sh 会自动完成：
  	1. 解压工具链（若未解压）
  	2. 执行 relocate-sdk.sh
  	3. 编译 C++ → libjsapi_editor.so
  	4. 复制到 ui/libs/
  	5. 首次自动 pnpm install
  	6. pnpm package 生成 .amr
  	7. 复制到 dist/miniapp-x7pro.amr

	产物：~/APPLinux/dist/miniapp-x7pro.amr
