#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EnvVault Setup Script
"""

from setuptools import setup, find_packages
from pathlib import Path

# 读取README
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

setup(
    name="envvault-cli",
    version="1.0.0",
    author="EnvVault Team",
    author_email="",
    description="智能终端环境变量管理引擎 | Lightweight Terminal Environment Variable Intelligent Management Engine",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/EnvVault",
    py_modules=["envvault"],
    install_requires=[
        "cryptography>=41.0.0",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "envvault=envvault:main",
            "ev=envvault:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Tools",
        "Topic :: System :: Systems Administration",
        "Topic :: Utilities",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
        "Environment :: Console",
    ],
    keywords="environment variables, env, dotenv, cli, terminal, security, encryption, developer-tools",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/EnvVault/issues",
        "Source": "https://github.com/yourusername/EnvVault",
    },
)
