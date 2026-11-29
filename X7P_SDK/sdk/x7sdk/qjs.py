"""QuickJS 2020-07-05 bytecode (.js.bin) toolchain wrapper.

Every JS file on the device is QuickJS 2020-07-05 ES-module bytecode:
    byte0 = 0x01 (BC_VERSION)
    leb128 atom-table length
    each atom: leb128 ((len<<1) | isWide) followed by the string bytes
"""
import os, re, subprocess, sys

from .config import ROOT

TOOLS = os.path.join(ROOT, "tools")
QJSC = os.path.join(TOOLS, "qjsc.exe" if os.name == "nt" else "qjsc")
PY = sys.executable


def _need(path):
    if not os.path.exists(path):
        raise FileNotFoundError(
            "%s not found - run 'python -m x7sdk.cli toolchain' for build instructions" % path)
    return path


def compile_js(js_path, bin_path=None, module=True):
    """Compile JS source into a device-loadable .js.bin. Returns output path."""
    js_path = os.path.abspath(js_path)
    if bin_path is None:
        bin_path = js_path + ".bin"
    qjsc = _need(QJSC)
    tmp_c = bin_path + ".tmp.c"
    cmd = [qjsc, "-c", "-o", tmp_c]
    if module:
        cmd.append("-m")
    cmd.append(js_path)
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError("qjsc failed on %s:\n%s" % (js_path, p.stderr))
    with open(tmp_c, "r", encoding="utf-8", errors="replace") as f:
        c = f.read()
    os.unlink(tmp_c)
    ms = re.findall(r"const uint8_t\s+\w+\[\d+\]\s*=\s*\{([^}]*)\}", c, re.DOTALL)
    if not ms:
        raise ValueError("no byte array found in qjsc output for %s" % js_path)
    data = bytes(int(x.strip(), 16) for x in ms[-1].split(",") if x.strip())
    if not data or data[0] != 0x01:
        raise ValueError("bad bytecode header: %r" % data[:4])
    with open(bin_path, "wb") as f:
        f.write(data)
    return bin_path


def _tool(name):
    p = os.path.join(TOOLS, name)
    if not os.path.exists(p):
        p = os.path.join(os.path.dirname(ROOT), "S7pro", "youdao-dictpen-s7pro-guide-main",
                         "host_tools", name)
    return p


def disasm(bin_path):
    return subprocess.run([PY, _tool("qjs_disasm.py"), bin_path],
                          capture_output=True, text=True).stdout


def dump(bin_path):
    return subprocess.run([PY, _tool("qjs_dumper.py"), bin_path],
                          capture_output=True, text=True).stdout


def decompile(bin_path):
    return subprocess.run([PY, _tool("falcon_qjs_decompiler.py"), bin_path],
                          capture_output=True, text=True).stdout
