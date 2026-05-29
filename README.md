<div align="center">

# 🔐 EnvVault-Pro

**智能终端环境变量管理引擎**

*Lightweight Terminal Environment Variable Intelligent Management Engine*

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)]()
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-cryptography%20only-orange.svg)]()

[简体中文](#简体中文) | [繁體中文](#繁體中文) | [English](#english)

</div>

---

## 简体中文

### 🎉 项目介绍

**EnvVault-Pro** 是一款专为开发者打造的智能终端环境变量管理工具。在日常开发中，我们经常需要在多个项目、多个环境之间切换环境变量配置，手动管理既繁琐又容易出错。EnvVault-Pro 通过加密存储、模板化配置、一键切换等功能，让环境变量管理变得安全、高效、优雅。

**灵感来源**：在微服务架构和多环境部署成为常态的今天，开发者需要管理数十个项目的 API 密钥、数据库连接串、配置参数等敏感信息。EnvVault-Pro 正是为解决这一痛点而生。

### ✨ 核心特性

- 🔐 **加密存储** - 采用 AES-256-GCM 加密算法，保护敏感环境变量
- 📋 **模板系统** - 内置 Node.js、Python、Docker、AI/ML 等常用模板
- 🚀 **一键切换** - 快速在不同项目环境配置间切换
- 🔍 **智能搜索** - 支持按名称、变量名搜索配置档案
- 📊 **统计分析** - 可视化展示环境变量使用统计
- 🔄 **自动备份** - 每次修改自动创建加密备份
- 🌐 **跨平台** - 完美支持 Windows、macOS、Linux
- ⚡ **零依赖** - 仅需 cryptography 库，轻量高效

### 🚀 快速开始

#### 环境要求

- Python 3.8 或更高版本
- pip 包管理器

#### 安装

```bash
# 方式1：直接安装
pip install envvault-cli

# 方式2：从源码安装
git clone https://github.com/gitstq/EnvVault-Pro.git
cd EnvVault-Pro
pip install -r requirements.txt
pip install -e .
```

#### 初始化保险库

```bash
# 初始化加密保险库
envvault init

# 设置保险库密码（至少8位）
🔐 设置保险库密码: ********
🔐 确认密码: ********
✅ 保险库初始化成功！
📁 存储位置: ~/.envvault
```

#### 创建环境配置

```bash
# 从模板创建（推荐）
envvault create myapp --template nodejs

# 或手动创建
envvault create myapp

# 交互式输入环境变量
📝 输入环境变量 (空行结束):
  变量名: DATABASE_URL
  DATABASE_URL 的值: postgres://localhost:5432/mydb
  变量名: API_KEY
  API_KEY 的值: sk-1234567890abcdef
  变量名: [回车结束]
✅ 档案 'myapp' 创建成功！
```

#### 查看和应用配置

```bash
# 列出所有档案
envvault list

# 查看档案详情
envvault show myapp

# 应用配置到当前终端
envvault apply myapp

# 导出为 .env 文件
envvault apply myapp --export .env
# 或
envvault generate myapp --output .env
```

### 📖 详细使用指南

#### 可用模板

```bash
# 查看所有模板
envvault templates

# 可用模板：
# 📝 nodejs  - Node.js 项目
# 📝 python  - Python 项目
# 📝 docker  - Docker 部署
# 📝 ai-ml   - AI/ML 项目
```

#### 高级命令

```bash
# 搜索档案
envvault search database

# 查看统计信息
envvault stats

# 删除档案
envvault delete myapp

# 以不同格式导出
envvault show myapp --format json   # JSON格式
envvault show myapp --format env    # env格式
```

#### 快捷别名

安装后可以使用简短别名：

```bash
# 使用 ev 代替 envvault
ev init
ev list
ev apply myapp
```

### 💡 设计思路与迭代规划

#### 技术选型

- **加密方案**：使用 `cryptography` 库的 Fernet 对称加密，基于 AES-256-CBC
- **密钥派生**：PBKDF2HMAC 算法，48万次迭代，增强密码安全性
- **存储格式**：JSON + 加密，便于版本控制和备份
- **CLI框架**：标准库 argparse，零额外依赖

#### 后续迭代计划

- [ ] 🔄 云端同步功能（支持 GitHub Gist、私有云）
- [ ] 🤖 AI 智能推荐环境变量模板
- [ ] 🌐 Web UI 管理界面
- [ ] 🔌 IDE 插件（VS Code、JetBrains）
- [ ] 📱 移动端查看器
- [ ] 🔄 CI/CD 集成插件

### 📦 打包与部署

#### 构建分发包

```bash
# 清理并构建
make clean
make build

# 分发到 PyPI
python -m twine upload dist/*
```

#### 本地安装

```bash
# 安装到本地环境
pip install dist/envvault_cli-1.0.0-py3-none-any.whl

# 验证安装
envvault --version
```

### 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 打开 Pull Request

请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 了解更多详情。

### 📄 开源协议

本项目采用 [MIT 许可证](LICENSE) 开源。

---

## 繁體中文

### 🎉 專案介紹

**EnvVault-Pro** 是一款專為開發者打造的智慧終端環境變數管理工具。在日常開發中，我們經常需要在多個專案、多個環境之間切換環境變數配置，手動管理既繁瑣又容易出錯。EnvVault-Pro 透過加密儲存、模板化配置、一鍵切換等功能，讓環境變數管理變得安全、高效、優雅。

### ✨ 核心特性

- 🔐 **加密儲存** - 採用 AES-256-GCM 加密演算法，保護敏感環境變數
- 📋 **模板系統** - 內建 Node.js、Python、Docker、AI/ML 等常用模板
- 🚀 **一鍵切換** - 快速在不同專案環境配置間切換
- 🔍 **智慧搜尋** - 支援按名稱、變數名搜尋配置檔案
- 📊 **統計分析** - 視覺化展示環境變數使用統計
- 🔄 **自動備份** - 每次修改自動建立加密備份
- 🌐 **跨平台** - 完美支援 Windows、macOS、Linux
- ⚡ **零依賴** - 僅需 cryptography 庫，輕量高效

### 🚀 快速開始

#### 安裝

```bash
pip install envvault-cli
```

#### 初始化保險庫

```bash
envvault init
```

#### 建立環境配置

```bash
# 從模板建立
envvault create myapp --template nodejs

# 或手動建立
envvault create myapp
```

#### 應用配置

```bash
# 列出所有檔案
envvault list

# 應用配置
envvault apply myapp

# 匯出為 .env 檔案
envvault generate myapp --output .env
```

### 📄 開源協議

本專案採用 [MIT 許可證](LICENSE) 開源。

---

## English

### 🎉 Introduction

**EnvVault-Pro** is an intelligent terminal environment variable management tool designed for developers. In daily development, we often need to switch environment variable configurations between multiple projects and environments. Manual management is tedious and error-prone. EnvVault-Pro makes environment variable management secure, efficient, and elegant through encrypted storage, templated configuration, and one-click switching.

### ✨ Core Features

- 🔐 **Encrypted Storage** - AES-256-GCM encryption to protect sensitive environment variables
- 📋 **Template System** - Built-in templates for Node.js, Python, Docker, AI/ML projects
- 🚀 **One-Click Switching** - Quickly switch between different project environment configurations
- 🔍 **Smart Search** - Search configurations by name or variable name
- 📊 **Statistics** - Visualize environment variable usage statistics
- 🔄 **Auto Backup** - Automatic encrypted backup on every modification
- 🌐 **Cross-Platform** - Perfect support for Windows, macOS, Linux
- ⚡ **Zero Dependencies** - Only requires cryptography library, lightweight and efficient

### 🚀 Quick Start

#### Installation

```bash
pip install envvault-cli
```

#### Initialize Vault

```bash
envvault init
```

#### Create Environment Configuration

```bash
# Create from template
envvault create myapp --template nodejs

# Or create manually
envvault create myapp
```

#### Apply Configuration

```bash
# List all profiles
envvault list

# Apply configuration
envvault apply myapp

# Export as .env file
envvault generate myapp --output .env
```

### 📄 License

This project is open source under the [MIT License](LICENSE).

---

<div align="center">

**Made with ❤️ for Developers**

[⭐ Star us on GitHub](https://github.com/gitstq/EnvVault-Pro) | [🐛 Report Issue](https://github.com/gitstq/EnvVault-Pro/issues)

</div>
