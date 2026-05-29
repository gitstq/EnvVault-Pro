#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EnvVault - 智能终端环境变量管理引擎
Lightweight Terminal Environment Variable Intelligent Management Engine

Author: AI Agent
Version: 1.0.0
License: MIT
"""

import os
import sys
import json
import argparse
import getpass
import hashlib
import base64
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional, Tuple
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


class EnvVault:
    """EnvVault 核心类"""
    
    VERSION = "1.0.0"
    
    def __init__(self):
        self.config_dir = Path.home() / ".envvault"
        self.config_file = self.config_dir / "config.json"
        self.vault_file = self.config_dir / "vault.enc"
        self.backup_dir = self.config_dir / "backups"
        self._ensure_directories()
        self._key = None
        
    def _ensure_directories(self):
        """确保配置目录存在"""
        self.config_dir.mkdir(exist_ok=True)
        self.backup_dir.mkdir(exist_ok=True)
        
    def _derive_key(self, password: str, salt: bytes) -> bytes:
        """从密码派生加密密钥"""
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=480000,
        )
        return base64.urlsafe_b64encode(kdf.derive(password.encode()))
    
    def _get_cipher(self, password: str) -> Fernet:
        """获取加密器"""
        salt_file = self.config_dir / ".salt"
        if salt_file.exists():
            salt = salt_file.read_bytes()
        else:
            salt = os.urandom(16)
            salt_file.write_bytes(salt)
        key = self._derive_key(password, salt)
        return Fernet(key)
    
    def _load_vault(self, password: str) -> Dict:
        """加载保险库数据"""
        if not self.vault_file.exists():
            return {"profiles": {}, "templates": {}, "history": []}
        
        cipher = self._get_cipher(password)
        encrypted_data = self.vault_file.read_bytes()
        
        try:
            decrypted_data = cipher.decrypt(encrypted_data)
            return json.loads(decrypted_data.decode())
        except Exception:
            print("❌ 密码错误或数据已损坏")
            sys.exit(1)
    
    def _save_vault(self, vault_data: Dict, password: str):
        """保存保险库数据"""
        cipher = self._get_cipher(password)
        json_data = json.dumps(vault_data, indent=2, ensure_ascii=False)
        encrypted_data = cipher.encrypt(json_data.encode())
        
        # 创建备份
        if self.vault_file.exists():
            backup_name = f"vault_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.enc"
            backup_path = self.backup_dir / backup_name
            backup_path.write_bytes(self.vault_file.read_bytes())
        
        self.vault_file.write_bytes(encrypted_data)
    
    def init_vault(self):
        """初始化保险库"""
        if self.vault_file.exists():
            confirm = input("⚠️  保险库已存在，是否重新初始化？(y/N): ")
            if confirm.lower() != 'y':
                print("已取消")
                return
        
        password = getpass.getpass("🔐 设置保险库密码: ")
        confirm_password = getpass.getpass("🔐 确认密码: ")
        
        if password != confirm_password:
            print("❌ 密码不匹配")
            return
        
        if len(password) < 8:
            print("❌ 密码长度至少8位")
            return
        
        vault_data = {
            "profiles": {},
            "templates": self._get_default_templates(),
            "history": [],
            "created_at": datetime.now().isoformat(),
            "version": self.VERSION
        }
        
        self._save_vault(vault_data, password)
        print("✅ 保险库初始化成功！")
        print(f"📁 存储位置: {self.config_dir}")
    
    def _get_default_templates(self) -> Dict:
        """获取默认模板"""
        return {
            "nodejs": {
                "name": "Node.js 项目",
                "vars": {
                    "NODE_ENV": "development",
                    "PORT": "3000",
                    "DATABASE_URL": "",
                    "JWT_SECRET": "",
                    "API_KEY": ""
                },
                "description": "Node.js Web应用标准环境变量"
            },
            "python": {
                "name": "Python 项目",
                "vars": {
                    "PYTHON_ENV": "development",
                    "DEBUG": "True",
                    "SECRET_KEY": "",
                    "DATABASE_URI": "",
                    "REDIS_URL": ""
                },
                "description": "Python Web应用标准环境变量"
            },
            "docker": {
                "name": "Docker 部署",
                "vars": {
                    "COMPOSE_PROJECT_NAME": "",
                    "DOCKER_REGISTRY": "",
                    "CONTAINER_PORT": "8080",
                    "LOG_LEVEL": "info"
                },
                "description": "Docker容器化部署环境变量"
            },
            "ai-ml": {
                "name": "AI/ML 项目",
                "vars": {
                    "OPENAI_API_KEY": "",
                    "HUGGINGFACE_TOKEN": "",
                    "MODEL_PATH": "./models",
                    "CUDA_VISIBLE_DEVICES": "0",
                    "BATCH_SIZE": "32"
                },
                "description": "AI/机器学习项目环境变量"
            }
        }
    
    def create_profile(self, name: str, template: Optional[str] = None):
        """创建环境配置档案"""
        password = getpass.getpass("🔐 输入保险库密码: ")
        vault = self._load_vault(password)
        
        if name in vault["profiles"]:
            confirm = input(f"⚠️  档案 '{name}' 已存在，是否覆盖？(y/N): ")
            if confirm.lower() != 'y':
                print("已取消")
                return
        
        profile_data = {
            "name": name,
            "vars": {},
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }
        
        # 使用模板
        if template and template in vault["templates"]:
            profile_data["vars"] = vault["templates"][template]["vars"].copy()
            print(f"📋 已应用模板: {vault['templates'][template]['name']}")
        
        # 交互式输入变量
        print("\n📝 输入环境变量 (空行结束):")
        while True:
            key = input("  变量名: ").strip()
            if not key:
                break
            value = input(f"  {key} 的值: ")
            profile_data["vars"][key] = value
        
        vault["profiles"][name] = profile_data
        vault["history"].append({
            "action": "create_profile",
            "profile": name,
            "timestamp": datetime.now().isoformat()
        })
        
        self._save_vault(vault, password)
        print(f"✅ 档案 '{name}' 创建成功！")
    
    def list_profiles(self):
        """列出所有档案"""
        password = getpass.getpass("🔐 输入保险库密码: ")
        vault = self._load_vault(password)
        
        if not vault["profiles"]:
            print("📭 暂无环境配置档案")
            return
        
        print("\n📁 环境配置档案列表:")
        print("-" * 60)
        for name, profile in vault["profiles"].items():
            var_count = len(profile["vars"])
            updated = profile.get("updated_at", "未知")[:19]
            print(f"  📄 {name}")
            print(f"     变量数: {var_count} | 更新于: {updated}")
        print("-" * 60)
        print(f"总计: {len(vault['profiles'])} 个档案")
    
    def show_profile(self, name: str, export_format: str = "table"):
        """显示档案详情"""
        password = getpass.getpass("🔐 输入保险库密码: ")
        vault = self._load_vault(password)
        
        if name not in vault["profiles"]:
            print(f"❌ 档案 '{name}' 不存在")
            return
        
        profile = vault["profiles"][name]
        
        if export_format == "json":
            print(json.dumps(profile, indent=2, ensure_ascii=False))
        elif export_format == "env":
            for key, value in profile["vars"].items():
                print(f'{key}="{value}"')
        else:
            print(f"\n📄 档案: {name}")
            print(f"创建时间: {profile.get('created_at', '未知')}")
            print(f"更新时间: {profile.get('updated_at', '未知')}")
            print("\n📝 环境变量:")
            print("-" * 50)
            for key, value in profile["vars"].items():
                masked = "*" * min(len(value), 20) if value else "(空)"
                print(f"  {key:<25} = {masked}")
            print("-" * 50)
    
    def apply_profile(self, name: str, export_file: Optional[str] = None):
        """应用环境配置"""
        password = getpass.getpass("🔐 输入保险库密码: ")
        vault = self._load_vault(password)
        
        if name not in vault["profiles"]:
            print(f"❌ 档案 '{name}' 不存在")
            return
        
        profile = vault["profiles"][name]
        
        if export_file:
            # 导出到文件
            env_content = "# EnvVault Generated Environment File\n"
            env_content += f"# Profile: {name}\n"
            env_content += f"# Generated: {datetime.now().isoformat()}\n\n"
            
            for key, value in profile["vars"].items():
                env_content += f'{key}="{value}"\n'
            
            Path(export_file).write_text(env_content)
            print(f"✅ 已导出到: {export_file}")
        else:
            # 应用到当前shell
            print(f"\n🚀 应用档案 '{name}':")
            print("-" * 50)
            for key, value in profile["vars"].items():
                os.environ[key] = value
                print(f"  export {key}=\"{value}\"")
            print("-" * 50)
            print("⚠️  注意: 环境变量仅在当前会话有效")
            print("💡 提示: 使用 --export 参数生成 .env 文件")
        
        # 记录历史
        vault["history"].append({
            "action": "apply_profile",
            "profile": name,
            "timestamp": datetime.now().isoformat()
        })
        self._save_vault(vault, password)
    
    def delete_profile(self, name: str):
        """删除档案"""
        password = getpass.getpass("🔐 输入保险库密码: ")
        vault = self._load_vault(password)
        
        if name not in vault["profiles"]:
            print(f"❌ 档案 '{name}' 不存在")
            return
        
        confirm = input(f"⚠️  确认删除档案 '{name}'? (yes/N): ")
        if confirm.lower() != 'yes':
            print("已取消")
            return
        
        del vault["profiles"][name]
        vault["history"].append({
            "action": "delete_profile",
            "profile": name,
            "timestamp": datetime.now().isoformat()
        })
        
        self._save_vault(vault, password)
        print(f"✅ 档案 '{name}' 已删除")
    
    def list_templates(self):
        """列出可用模板"""
        password = getpass.getpass("🔐 输入保险库密码: ")
        vault = self._load_vault(password)
        
        print("\n📋 可用模板列表:")
        print("-" * 60)
        for key, template in vault["templates"].items():
            print(f"  📝 {key}")
            print(f"     名称: {template['name']}")
            print(f"     描述: {template['description']}")
            print(f"     变量: {', '.join(template['vars'].keys())}")
            print()
        print("-" * 60)
    
    def generate_env_file(self, name: str, output: str = ".env"):
        """生成 .env 文件"""
        password = getpass.getpass("🔐 输入保险库密码: ")
        vault = self._load_vault(password)
        
        if name not in vault["profiles"]:
            print(f"❌ 档案 '{name}' 不存在")
            return
        
        profile = vault["profiles"][name]
        
        env_lines = [
            "# ==========================================",
            "# EnvVault Generated Environment File",
            f"# Profile: {name}",
            f"# Generated: {datetime.now().isoformat()}",
            "# ==========================================",
            ""
        ]
        
        for key, value in profile["vars"].items():
            env_lines.append(f'{key}="{value}"')
        
        env_content = "\n".join(env_lines)
        Path(output).write_text(env_content)
        
        print(f"✅ 环境文件已生成: {output}")
        print(f"📊 包含 {len(profile['vars'])} 个环境变量")
    
    def search_profiles(self, keyword: str):
        """搜索档案"""
        password = getpass.getpass("🔐 输入保险库密码: ")
        vault = self._load_vault(password)
        
        results = []
        for name, profile in vault["profiles"].items():
            if keyword.lower() in name.lower():
                results.append((name, profile))
            else:
                for var_key in profile["vars"].keys():
                    if keyword.lower() in var_key.lower():
                        results.append((name, profile))
                        break
        
        if not results:
            print(f"🔍 未找到匹配 '{keyword}' 的档案")
            return
        
        print(f"\n🔍 找到 {len(results)} 个匹配结果:")
        print("-" * 60)
        for name, profile in results:
            print(f"  📄 {name} ({len(profile['vars'])} 个变量)")
        print("-" * 60)
    
    def show_stats(self):
        """显示统计信息"""
        password = getpass.getpass("🔐 输入保险库密码: ")
        vault = self._load_vault(password)
        
        total_profiles = len(vault["profiles"])
        total_vars = sum(len(p["vars"]) for p in vault["profiles"].values())
        total_templates = len(vault["templates"])
        
        print("\n📊 EnvVault 统计信息:")
        print("-" * 40)
        print(f"  📁 配置档案: {total_profiles}")
        print(f"  🔧 环境变量: {total_vars}")
        print(f"  📋 模板数量: {total_templates}")
        print(f"  📜 操作历史: {len(vault['history'])}")
        print("-" * 40)
        
        if vault["history"]:
            print("\n📜 最近操作:")
            for record in vault["history"][-5:]:
                action_icon = "📝" if record["action"] == "create_profile" else "🚀" if record["action"] == "apply_profile" else "🗑️"
                print(f"  {action_icon} {record['action']} - {record.get('profile', 'N/A')} ({record['timestamp'][:19]})")


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="EnvVault - 智能终端环境变量管理引擎",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  envvault init                    # 初始化保险库
  envvault create myapp --template nodejs  # 从模板创建档案
  envvault list                    # 列出所有档案
  envvault apply myapp             # 应用档案到当前环境
  envvault apply myapp --export .env  # 导出为 .env 文件
  envvault show myapp              # 查看档案详情
  envvault delete myapp            # 删除档案
  envvault templates               # 查看可用模板
  envvault stats                   # 查看统计信息
        """
    )
    
    parser.add_argument("--version", action="version", version=f"EnvVault {EnvVault.VERSION}")
    
    subparsers = parser.add_subparsers(dest="command", help="可用命令")
    
    # init
    subparsers.add_parser("init", help="初始化保险库")
    
    # create
    create_parser = subparsers.add_parser("create", help="创建新档案")
    create_parser.add_argument("name", help="档案名称")
    create_parser.add_argument("--template", "-t", help="使用模板")
    
    # list
    subparsers.add_parser("list", help="列出所有档案")
    
    # show
    show_parser = subparsers.add_parser("show", help="查看档案详情")
    show_parser.add_argument("name", help="档案名称")
    show_parser.add_argument("--format", choices=["table", "json", "env"], default="table", help="输出格式")
    
    # apply
    apply_parser = subparsers.add_parser("apply", help="应用档案")
    apply_parser.add_argument("name", help="档案名称")
    apply_parser.add_argument("--export", "-e", help="导出到文件")
    
    # delete
    delete_parser = subparsers.add_parser("delete", help="删除档案")
    delete_parser.add_argument("name", help="档案名称")
    
    # templates
    subparsers.add_parser("templates", help="列出可用模板")
    
    # generate
    gen_parser = subparsers.add_parser("generate", help="生成 .env 文件")
    gen_parser.add_argument("name", help="档案名称")
    gen_parser.add_argument("--output", "-o", default=".env", help="输出文件路径")
    
    # search
    search_parser = subparsers.add_parser("search", help="搜索档案")
    search_parser.add_argument("keyword", help="搜索关键词")
    
    # stats
    subparsers.add_parser("stats", help="显示统计信息")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    vault = EnvVault()
    
    commands = {
        "init": vault.init_vault,
        "create": lambda: vault.create_profile(args.name, args.template),
        "list": vault.list_profiles,
        "show": lambda: vault.show_profile(args.name, args.format),
        "apply": lambda: vault.apply_profile(args.name, args.export),
        "delete": lambda: vault.delete_profile(args.name),
        "templates": vault.list_templates,
        "generate": lambda: vault.generate_env_file(args.name, args.output),
        "search": lambda: vault.search_profiles(args.keyword),
        "stats": vault.show_stats,
    }
    
    try:
        commands[args.command]()
    except KeyboardInterrupt:
        print("\n\n⚠️  操作已取消")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
