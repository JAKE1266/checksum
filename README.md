> **已并入 [pykit](https://github.com/JAKE1266/pykit)，请使用 pykit checksum** — 本仓库保留为历史参考。

# checksum

> 零依赖的批量校验和工具:生成 sha256sum 兼容清单,一条命令逐条校验。
> 发布文件先出清单,下载方一条命令验证——坏包当场现形。

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)
![Tests](https://img.shields.io/badge/tests-20%20passing-success)

## ✨ 特性

- 🔐 **三算法**:sha256 / sha1 / md5(标准库 hashlib,分块读取内存恒定)
- 📋 **清单兼容**:sha256sum 风格 `摘要  路径` 格式,支持 `#` 注释、含空格及尾部空白路径
- 🚨 **明确报告**:缺失与摘要不符分别列出,附预期/实际值;退出码 0/1
- 📤 **`--json`** 结构化输出
- 🧪 **20 个单元测试**(sha256("abc") 等已知向量锚定);三系统真实 wheel CI

## 📦 安装

```bash
python -m pip install .
checksum --version
```

源码开发时可运行:

```bash
PYTHONPATH=src python -m checksum --help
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
├── .github/workflows/ci.yml   # CI:真实 wheel × 三系统 × Python 3.9/3.11/3.13
├── src/checksum/
│   ├── core/manifest.py       # 摘要计算 / 清单解析 / 校验报告
│   └── cli.py                 # gen / verify 子命令
├── tests/                     # 20 个单元测试与已安装冒烟
└── pyproject.toml
```

## 🧪 开发与测试

```bash
python -m pip install .
python -m unittest discover -s tests -v
```

## 🗺 路线图

- [ ] `--relative` 以清单所在目录为基准解析路径
- [ ] sha512 支持
- [ ] 递归目录批量生成

## 📄 许可证

[MIT](LICENSE) —— 可自由使用、修改与分发。

---

*同系列项目:[PyToolBox](https://github.com/JAKE1266/py-toolbox) 多功能工具箱 · [CashBook](https://github.com/JAKE1266/cashbook) 命令行记账本 · [gitdash](https://github.com/JAKE1266/gitdash) Git 终端仪表盘 · [DevBox](https://github.com/JAKE1266/devbox) 前端开发工具箱 · [csvq](https://github.com/JAKE1266/csvq) SQL 查 CSV · [cjktable](https://github.com/JAKE1266/cjktable) CJK 排版微库 · [duviz](https://github.com/JAKE1266/duviz) 磁盘占用可视化 · [httpoke](https://github.com/JAKE1266/httpoke) HTTP 调试工具 · [mdown](https://github.com/JAKE1266/mdown) Markdown→HTML · [msite](https://github.com/JAKE1266/msite) 静态文档站 · [crony](https://github.com/JAKE1266/crony) cron 表达式解析 · [pomo](https://github.com/JAKE1266/pomo) 番茄钟 · [termplot](https://github.com/JAKE1266/termplot) 终端数据图表 · [filewatch](https://github.com/JAKE1266/filewatch) 目录变更监控 · [packpeek](https://github.com/JAKE1266/packpeek) 压缩包检查与安全解压 · [statline](https://github.com/JAKE1266/statline) 统计摘要 · [difftool](https://github.com/JAKE1266/difftool) 文本差异 · [wordfreq](https://github.com/JAKE1266/wordfreq) 词频统计 · [hexview](https://github.com/JAKE1266/hexview) 十六进制查看器 · [quicktodo](https://github.com/JAKE1266/quicktodo) 待办清单 · [envcheck](https://github.com/JAKE1266/envcheck) .env 校验 · [ipcalc](https://github.com/JAKE1266/ipcalc) 子网计算器 · [quickjournal](https://github.com/JAKE1266/quickjournal) 速记日志 · [csv2md](https://github.com/JAKE1266/csv2md) CSV→Markdown · [namecase](https://github.com/JAKE1266/namecase) 命名风格转换 · [dirsinc](https://github.com/JAKE1266/dirsinc) 目录增量同步 · [stopwatch](https://github.com/JAKE1266/stopwatch) 正计时秒表 · [wordwrap](https://github.com/JAKE1266/wordwrap) 按显示宽度换行 · [mdtoc](https://github.com/JAKE1266/mdtoc) Markdown 目录生成 · [gitignore-gen](https://github.com/JAKE1266/gitignore-gen) .gitignore 模板 · [filefind](https://github.com/JAKE1266/filefind) 文件搜索 · [filedupe](https://github.com/JAKE1266/filedupe) 重复文件查找 · [passgen](https://github.com/JAKE1266/passgen) 密码/口令生成 · [logparse](https://github.com/JAKE1266/logparse) 访问日志分析 · [batchrename](https://github.com/JAKE1266/batchrename) 批量重命名 · [srttool](https://github.com/JAKE1266/srttool) SRT 字幕工具 · [unitconv](https://github.com/JAKE1266/unitconv) 单位换算 · [csvlint](https://github.com/JAKE1266/csvlint) CSV 数据校验 · [datecalc](https://github.com/JAKE1266/datecalc) 日期计算 · [jsonfmt](https://github.com/JAKE1266/jsonfmt) JSON 格式化 · [colortool](https://github.com/JAKE1266/colortool) 颜色换算与对比度 · [codec](https://github.com/JAKE1266/codec) 编解码工具 · [emoji](https://github.com/JAKE1266/emoji) emoji 处理*
