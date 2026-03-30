# -*- coding: utf-8 -*-
"""
eb_edu CLI - 电商教学平台命令行工具
"""

from setuptools import setup, find_namespace_packages

setup(
    name="cli-anything-eb-edu",
    version="1.0.0",
    description="CLI harness for eb-edu teaching platform",
    long_description="""\
eb_edu CLI - 电商教学平台命令行工具

基于 CLI-Anything 方法论构建的 Python CLI 工具，用于管理电商教学
平台的多高校、多班级、多角色用户体系。

主要功能:
- 认证管理 (登录/登出/拼音登录)
- 学校管理 (CRUD)
- 班级管理 (CRUD/学生分配)
- 用户管理 (CRUD/Excel批量导入)
- 系统管理 (健康检查)

支持角色: ADMIN / SCHOOL_ADMIN / TEACHER / STUDENT

安装:
    pip install -e .

使用:
    eb-edu --help
    eb-edu auth login -u admin -p
    eb-edu school list
    eb-edu class create -n 电商1班 -g 2024 -s <school_id>
    eb-edu user import-students -f students.xlsx -c <class_id>
""",
    long_description_content_type="text/markdown",
    author="stigmergy Team",
    author_email="team@stigmergy.com",
    url="https://github.com/stigmergy/stigmergy-eb-edu",
    packages=find_namespace_packages(include=["cli_anything.*"]),
    python_requires=">=3.10",
    install_requires=[
        "click>=8.0.0",
        "requests>=2.28.0",
        "requests-toolbelt>=1.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "responses>=0.21.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "eb-edu=cli_anything.eb_edu.eb_edu_cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "Intended Audience :: Education",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Education",
        "Topic :: Office/Business",
    ],
    keywords="cli education e-commerce medusa teaching platform",
    license="MIT",
)
