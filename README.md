# 🐍 Python uv 项目模板

使用 [uv](https://github.com/astral-sh/uv) 管理的 Python 项目模板。

## 快速开始

```bash
# 安装 uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# 创建虚拟环境
uv venv
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\activate     # Windows

# 安装依赖
uv sync

# 运行项目
uv run python src/my_app/main.py

# 运行测试
uv run pytest

# 代码检查与格式化
uv run ruff check
uv run ruff format

# 构建项目
uv build

# 构建镜像
uv build --image

# 构建镜像并推送到 Docker Hub
uv build --image --push
``` 

## 项目结构
- `src/my_app/` - 主程序代码
- `tests/` - 测试代码
- `pyproject.toml` - 项目配置和依赖
- `uv.lock` - 依赖锁文件

## 生成 `uv.lock`
在项目根目录运行：
```bash
uv lock
```
这会根据 `pyproject.toml` 生成锁文件。

---

## 💡 使用方法

1. 复制整个 `python-uv-template` 目录
2. 重命名为你的项目名称
3. 修改 `pyproject.toml` 中的 `name` 和 `description`
4. 开始开发！

---

## 🚀 常用命令

```bash
# 创建并激活虚拟环境
uv venv
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\activate     # Windows

# 安装依赖
uv sync

# 安装新依赖
uv add <package>

# 安装开发依赖
uv add --dev <package>

# 运行项目
uv run python src/my_app/main.py

# 运行测试
uv run pytest

# 代码检查与格式化
uv run ruff check
uv run ruff format
```