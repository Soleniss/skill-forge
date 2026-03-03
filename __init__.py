#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Skill Forge - 元技能：创建、改进、测试、评估其他技能

Copyright (c) 2026 Claude
Licensed under the MIT License

版本: 1.0.0-release
作者: Claude
许可: MIT License

这是一个安全的、隐私保护的技能生成器，用于创建和管理其他技能模块。

主要功能:
  - forge_skill: 创建新技能
  - improve_skill: 分析和改进技能
  - test_skill: 运行测试
  - evaluate_skill: 多维度评分
  - benchmark_skill: 性能指标
  - optimize_triggers: 改进触发词

安全特性:
  - 路径遍历保护
  - 命令注入防护
  - 文件注入防护
  - 加密历史记录
  - 无数据收集
  - 纯本地运行

使用示例:
    from skill_forge import SafeSkillForge

    forge = SafeSkillForge(
        workspace="my_skills",
        safe_mode=True
    )

    result = forge.forge_skill(
        name="my_skill",
        description="我的技能",
        category="utility"
    )

更多信息请参阅:
  - README.md: 完整文档
  - SECURITY_CHECKLIST.md: 安全检查清单
  - RELEASE_NOTES.md: 发布说明
"""

__version__ = "1.0.0"
__author__ = "Claude"
__license__ = "MIT"

# 导入生产版本（安全加固版本）
from skill_forge_release import SafeSkillForge, SecurityValidator, SecureHistory

__all__ = [
    "SafeSkillForge",
    "SecurityValidator",
    "SecureHistory",
    "__version__",
    "__author__",
    "__license__",
]
