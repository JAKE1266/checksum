# 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式,
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [1.0.0] - 2026-11-28

### 新增
- `gen` 批量生成校验和清单(sha256sum 兼容格式:`摘要  路径`)
- `verify` 逐条校验:文件缺失 / 摘要不符分别报告,退出码 0/1
- 算法 sha256 / sha1 / md5(标准库 hashlib,分块读取内存恒定)
- `--json` 结构化输出;清单支持 `#` 注释与含空格路径
- 16 个单元测试(已知向量锚定);GitHub Actions 三系统 × 三 Python 版本 CI
