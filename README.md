# DataProcessor

一个轻量级的本地数据处理工具，专注于 CSV 和 JSON 文件的合并、清洗与格式化。

## ✨ 功能特点

- **多文件合并**：支持将多个列名相同的 CSV 文件合并为一个。
- **灵活读写**：封装了标准的 `csv` 和 `json` 操作，支持追加写入 (`append`) 和覆盖写入 (`write`)。
- **路径管理**：内置 `init_path` 模块，自动处理相对路径与绝对路径，防止文件找不到。
- **模块化设计**：核心逻辑 (`core`) 与输入输出 (`io`) 分离，易于扩展。

## 🚀 快速开始

### 1. 安装
推荐使用开发模式安装，方便后续修改代码即时生效：

```bash
git clone <https://github.com/lirushen6/liu-world>
cd DataProcessor
pip install -e .