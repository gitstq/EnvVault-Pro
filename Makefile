# EnvVault Makefile
.PHONY: help install install-dev test clean build lint format

help:
	@echo "EnvVault - 智能终端环境变量管理引擎"
	@echo ""
	@echo "可用命令:"
	@echo "  make install      - 安装依赖"
	@echo "  make install-dev  - 安装开发依赖"
	@echo "  make test         - 运行测试"
	@echo "  make build        - 构建分发包"
	@echo "  make clean        - 清理构建文件"
	@echo "  make lint         - 代码检查"
	@echo "  make format       - 代码格式化"

install:
	pip install -r requirements.txt
	pip install -e .

install-dev:
	pip install -r requirements.txt
	pip install -e ".[dev]"

test:
	python -m pytest tests/ -v

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf __pycache__/
	rm -rf .pytest_cache/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

build: clean
	python setup.py sdist bdist_wheel

lint:
	python -m flake8 envvault.py --max-line-length=120
	python -m pylint envvault.py --disable=C0103,R0903

format:
	python -m black envvault.py --line-length=120
