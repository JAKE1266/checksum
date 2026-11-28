# checksum

> 零依赖的批量校验和工具:生成 sha256sum 兼容清单,一条命令逐条校验。
> 发布文件先出清单,下载方一条命令验证——坏包当场现形。

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)
![Tests](https://img.shields.io/badge/tests-16%20passing-success)

## ✨ 特性

- 🔐 **三算法**:sha256 / sha1 / md5(标准库 hashlib,分块读取内存恒定)
- 📋 **清单兼容**:sha256sum 风格 `摘要  路径` 格式,支持 `#` 注释与含空格路径
- 🚨 **明确报告**:缺失与摘要不符分别列出,附预期/实际值;退出码 0/1
- 📤 **`--json`** 结构化输出
- 🧪 **16 个单元测试**(sha256("abc") 等已知向量锚定);三系统 CI

## 📦 安装

```bash
git clone https://github.com/JAKE1266/checksum.git
cd checksum
python -m checksum --help    # 克隆即用

pip install .                # 或安装为命令(获得 checksum 命令)
```

## 🚀 快速上手

```bash
checksum gen release.zip notes.md -o checksums.sha256   # 发布前生成清单
checksum verify checksums.sha256                         # 下载后逐条校验
checksum gen big.iso -a md5 --json                       # JSON 输出
```

### 效果预览

```
$ checksum verify checksums.sha256
[OK] 全部通过:1 个文件

# 若文件被篡改:
[!!] demo.zip
     预期 1ed513410d77787285fbfb286d7bf6b0786a0ddfdcd068d1d3224a3e3c3efd78
     实际 06c9c46ca6d42f6ee7994823417b7955695508131e8f21ec46ad2e3351af148a
[--] 已校验 1 个,其中 0 个通过、1 个失败、0 个缺失
```

## ❓ 常见问题

**Q: 清单格式与 sha256sum 通用吗?**
是。`摘要  路径` 双空格格式与 GNU coreutils 的 sha256sum 输出兼容,
可直接被其 `-c` 消费(反之亦然)。

**Q: 大文件会撑爆内存吗?**
不会。64KB 分块读取,内存占用恒定。

**Q: 想发布到 PyPI?**
`checksum` 是占位名,发布前请在 `pyproject.toml` 换一个未被占用的名字。

## 📁 项目结构

```
checksum/
├── .github/workflows/ci.yml   # CI:三系统 × Python 3.9-3.13(生成→校验冒烟)
├── src/checksum/
│   ├── core/manifest.py       # 摘要计算 / 清单解析 / 校验报告
│   └── cli.py                 # gen / verify 子命令
├── tests/                     # 16 个单元测试
└── pyproject.toml
```

## 🧪 开发与测试

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## 🗺 路线图

- [ ] `--relative` 以清单所在目录为基准解析路径
- [ ] sha512 支持
- [ ] 递归目录批量生成

## 📄 许可证

[MIT](LICENSE) —— 可自由使用、修改与分发。

---

*同系列项目:[PyToolBox](https://github.com/JAKE1266/py-toolbox) · [CashBook](https://github.com/JAKE1266/cashbook) · [gitdash](https://github.com/JAKE1266/gitdash) · [DevBox](https://github.com/JAKE1266/devbox) · [csvq](https://github.com/JAKE1266/csvq) · [cjktable](https://github.com/JAKE1266/cjktable) · [duviz](https://github.com/JAKE1266/duviz) · [httpoke](https://github.com/JAKE1266/httpoke) · [mdown](https://github.com/JAKE1266/mdown) · [msite](https://github.com/JAKE1266/msite) · [crony](https://github.com/JAKE1266/crony) · [pomo](https://github.com/JAKE1266/pomo) · [termplot](https://github.com/JAKE1266/termplot) · [filewatch](https://github.com/JAKE1266/filewatch) · [packpeek](https://github.com/JAKE1266/packpeek) · [statline](https://github.com/JAKE1266/statline) · [difftool](https://github.com/JAKE1266/difftool) · [wordfreq](https://github.com/JAKE1266/wordfreq) · [hexview](https://github.com/JAKE1266/hexview) · [quicktodo](https://github.com/JAKE1266/quicktodo) · [envcheck](https://github.com/JAKE1266/envcheck) · [ipcalc](https://github.com/JAKE1266/ipcalc) · [quickjournal](https://github.com/JAKE1266/quickjournal) · [csv2md](https://github.com/JAKE1266/csv2md) · [namecase](https://github.com/JAKE1266/namecase) · [dirsinc](https://github.com/JAKE1266/dirsinc) · [stopwatch](https://github.com/JAKE1266/stopwatch) · [wordwrap](https://github.com/JAKE1266/wordwrap)*
