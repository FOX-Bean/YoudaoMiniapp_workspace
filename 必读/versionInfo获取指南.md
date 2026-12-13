versionInfo.tar.gz 的作用是把词典笔设备上真实的头文件和动态库“搬”到电脑上，让交叉编译时用的库与设备上运行的库完全一致。
现已配置到APPLinux项目里面，不需要对它进行任何操作，仅在版本变更导致旧的库编译出的 amr 不能正常使用需要重新获取

如何重新获取 versionInfo.tar.gz 并且配置？

## 1. Windows 上需要安装

| 工具 | 用途 | 下载 |
|---|---|---|
| **Git Bash** | 提供 Linux 风格的命令行，自带 `curl`、`tar`、`grep`、`sed` | https://git-scm.com/download/win |
| **adb** | 与词典笔通信 | 通常随 Android SDK 安装，或单独下载 platform-tools |

安装 Git Bash 时一路默认即可。安装完成后，在开始菜单里能找到 **Git Bash**

安装 adb 后，需要把 adb 所在目录加入系统 `PATH`。验证方法：打开 Windows 的 CMD 或 PowerShell，输入：

```cmd
adb version
```

能输出版本号即成功

## 2. 词典笔准备

- 词典笔已开启 adb 调试
- 词典笔已 root
- 用 USB 线连接词典笔和电脑

在 Windows CMD 里确认设备可见：

```cmd
adb devices
```

## 3. Ubuntu 准备

Ubuntu 可以是虚拟机，也可以是物理机,只需要：

- 用户名不要是中文
- 能接收从 Windows 传过来的文件
- 项目源码已经放在 `~/<项目名>` 目录下
- 项目里有一个 `jsapi/` 子目录，用来存放 `include/`、`lib/`、`toolchains/`

不需要安装编译工具，这一步只配置

---

# 在 Windows Git Bash 中生成 `versionInfo.tar.gz`

## 1. 打开 Git Bash，进入工作目录

在开始菜单打开 **Git Bash**,然后创建一个专门的工作目录，比如 `D:\versionInfo_build`：

```bash
cd /d/
mkdir -p versionInfo_build
cd versionInfo_build
```

注意：Git Bash 里 `D:\` 写成 `/d/`。

## 2. 关闭 MSYS 路径转换（非常重要）

Git Bash 会自动把 `/userdisk/...` 这类路径转换成 Windows 路径，导致 `adb shell` 命令出错。执行一次：

```bash
export MSYS_NO_PATHCONV=1
```

这条命令只在当前 Git Bash 窗口有效,如果你关掉重开，需要重新执行，强烈建议不要关闭此 Git bash 窗口，后续需要大量使用

## 3. 确认设备连接和 root 权限

adb shell 输出类似：[root@YoudaoDictionaryPen-xxx:/oem/YoudaoDictPen/output]#

## 4. 查找设备上真实的库文件

设备上的 `/usr/lib/libcurl.so` 通常是一个软链接，指向真正的文件，执行：

```bash
adb shell ls -l /usr/lib/libcurl.so
adb shell ls -l /usr/lib/libsqlite3.so
```

你会看到类似：

```
lrwxrwxrwx ... /usr/lib/libcurl.so -> libcurl.so.4.7.0
lrwxrwxrwx ... /usr/lib/libsqlite3.so -> libsqlite3.so.0.8.6
```

记下箭头后面的真实文件名。不同设备可能不同

例如：
- `<libcurl真实名>` = `libcurl.so.4.7.0`
- `<libsqlite3真实名>` = `libsqlite3.so.0.8.6`

## 5. 拉取真实库文件到本地

```bash
adb pull /usr/lib/<libcurl真实名> ./libcurl.so
adb pull /usr/lib/<libsqlite3真实名> ./libsqlite3.so
```

文件大小通常几百 KB 到 1 MB 左右

## 6. 获取库的版本号

在设备上读取版本字符串：

```bash
adb shell strings /usr/lib/<libcurl真实名> | grep -m1 'libcurl/'
adb shell strings /usr/lib/<libsqlite3真实名> | grep -m1 -E '[0-9]{4}-[0-9]{2}-[0-9]{2}'
```

例如输出：

```
libcurl/7.79.1
2022-07-21 15:00:00
```

记录：
- curl 版本：`7.79.1`
- sqlite3 年份：`2022`
- sqlite3 版本：从库文件名或 `strings` 中找，通常形如 `3.39.2`

## 7. 下载对应版本的源码包

### curl

```bash
curl -L -o curl-7.79.1.tar.gz https://curl.se/download/curl-7.79.1.tar.gz
tar -xzf curl-7.79.1.tar.gz
```

把 `7.79.1` 替换成你实际记录的版本。

### sqlite3

SQLite 的 autoconf 版本号计算方式：`3.39.2` → `3390200`。  
规则：主版本 3，次版本 39，补丁 2，后面补 `00`。

```bash
curl -L -o sqlite-autoconf-3390200.tar.gz https://www.sqlite.org/2022/sqlite-autoconf-3390200.tar.gz
tar -xzf sqlite-autoconf-3390200.tar.gz
```

把 `2022` 和 `3390200` 替换成你实际的年份和版本号。  
SQLite 下载页：https://www.sqlite.org/download.html

## 8. 创建 versionInfo 目录结构

```bash
mkdir -p versionInfo/include/curl
mkdir -p versionInfo/include/sqlite3
mkdir -p versionInfo/lib
```

## 9. 复制头文件和库文件

把 `curl-7.79.1` 和 `sqlite-autoconf-3390200` 替换成你实际解压出来的目录名

```bash
# curl 头文件
cp curl-7.79.1/include/curl/*.h versionInfo/include/curl/

# sqlite3 头文件
cp sqlite-autoconf-3390200/*.h versionInfo/include/sqlite3/

# 设备库文件
cp libcurl.so versionInfo/lib/
cp libsqlite3.so versionInfo/lib/
```


## 10. 打包成 versionInfo.tar.gz

```bash
tar -czf versionInfo.tar.gz -C versionInfo .
```

## 11. 验证包内容

```bash
tar -tzf versionInfo.tar.gz
```

应看到类似：

```
./include/curl/curl.h
./include/curl/easy.h
...
./include/sqlite3/sqlite3.h
./include/sqlite3/sqlite3ext.h
./lib/libcurl.so
./lib/libsqlite3.so
```

如果内容正确，`versionInfo.tar.gz` 就生成好了

## 12. 清理临时文件（可选）

```bash
rm -rf curl-7.79.1 curl-7.79.1.tar.gz
rm -rf sqlite-autoconf-3390200 sqlite-autoconf-3390200.tar.gz
rm -rf versionInfo libcurl.so libsqlite3.so
```

只保留 `versionInfo.tar.gz` 即可

---

# 把 `versionInfo.tar.gz` 配置到 Ubuntu 项目中

## 1. 把文件传到 Ubuntu

用 VMware 共享文件夹、拖拽、或 scp，把 `versionInfo.tar.gz` 放到 Ubuntu 的 `~/<项目名>/` 目录下

（注：“~/”指的是 Linux 的一种简写等价于 /home/<Your_user_name>/<Your_Project> 类似 Windows 的 C:\Users\Administrator）

假设项目根目录是 `~/<项目名>`

## 2. 解压到项目的 jsapi 目录

```bash
cd ~/<项目名>
tar -xzf versionInfo.tar.gz -C ./jsapi
```

注意：项目里必须有一个 `jsapi/` 子目录。如果项目结构不同，请把 `./jsapi` 换成实际存放头文件和库的目录。

## 3. 验证解压结果

```bash
ls jsapi/include/curl/
ls jsapi/include/sqlite3/
ls jsapi/lib/
```

应看到：
- `jsapi/include/curl/` 下有 `curl.h` 等
- `jsapi/include/sqlite3/` 下有 `sqlite3.h`、`sqlite3ext.h`
- `jsapi/lib/` 下有 `libcurl.so`、`libsqlite3.so`

## 4. 检查库文件架构

```bash
file jsapi/lib/libcurl.so
file jsapi/lib/libsqlite3.so
```

输出应包含 `ELF 64-bit LSB shared object, ARM aarch64` 或 `ELF 32-bit LSB shared object, ARM`

- 如果是 `aarch64`，说明设备是 64 位，后续编译要用 aarch64 工具链。
- 如果是 `arm` 32 位，说明设备是 32 位，后续要用 armv7 工具链。

这一步决定了你之后选哪种交叉编译器。

## 5. 完成

到这里，`versionInfo.tar.gz` 已经正确配置到项目里。
头文件和库都已就位，后续只需要准备对应的交叉编译工具链，就可以开始编译

---

