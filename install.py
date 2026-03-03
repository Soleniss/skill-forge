#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Skill Forge 安装脚本
> 一键安装和配置 Skill Forge
"""

import os
import sys
import shutil
import json
from pathlib import Path


def install_skill_forge(target_dir: str = None) -> dict:
    """
    安装 Skill Forge

    Args:
        target_dir: 目标目录（默认为当前目录的 skills/）

    Returns:
        安装结果
    """
    print("=" * 60)
    print("Skill Forge 安装程序")
    print("=" * 60)
    print()

    # 确定目标目录
    if target_dir:
        target = Path(target_dir).resolve()
    else:
        target = Path.cwd() / "skills"

    print(f"[目标目录] {target}")
    print()

    # 创建目录结构
    print("[步骤1] 创建目录结构...")
    directories = [
        target,
        target / "skill_forge",
        target / ".skillforge" / "templates",
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
        print(f"  创建: {directory}")

    print()

    # 复制文件
    print("[步骤2] 复制文件...")
    source_dir = Path(__file__).parent

    files_to_copy = [
        ("skill.py", "skill_forge/skill.py"),
        ("__init__.py", "skill_forge/__init__.py"),
        ("skill.json", "skill_forge/skill.json"),
        ("config.json", "skillforge_config.json"),
    ]

    for src_name, dst_name in files_to_copy:
        src = source_dir / src_name
        dst = target / dst_name
        if src.exists():
            shutil.copy2(src, dst)
            print(f"  复制: {dst_name}")
        else:
            print(f"  跳过: {src_name} (不存在)")

    print()

    # 创建配置文件
    print("[步骤3] 创建配置文件...")
    config = {
        "workspace": "skills",
        "template_dir": ".skillforge/templates",
        "history_file": "forge_history.json",
        "author": os.environ.get("USER", "User"),
        "version": "1.0.0"
    }

    config_file = target.parent / "skillforge_config.json"
    with open(config_file, 'w', encoding='utf-8') as f:
        json.dump(config, f, ensure_ascii=False, indent=2)
    print(f"  创建: {config_file}")

    print()

    # 创建示例配置
    print("[步骤4] 创建使用示例...")
    example_code = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Skill Forge 使用示例"""

from skill_forge import SkillForge, SkillSpec

# 方式1: 使用默认配置
forge = SkillForge()

# 方式2: 指定工作区
forge = SkillForge(workspace="my_skills")

# 方式3: 使用配置文件
forge = SkillForge(config="skillforge_config.json")

# 创建新技能
spec = SkillSpec(
    name="my_skill",
    description="我的技能",
    category="utility",
    capabilities=["process", "analyze"]
)
result = forge.forge_skill(spec)

print(f"创建成功: {result['success']}")
print(f"路径: {result['path']}")
'''

    example_file = target.parent / "skill_forge_example.py"
    with open(example_file, 'w', encoding='utf-8') as f:
        f.write(example_code)
    print(f"  创建: {example_file}")

    print()

    # 验证安装
    print("[步骤5] 验证安装...")
    try:
        sys.path.insert(0, str(target))
        from skill_forge import SkillForge
        test_forge = SkillForge()
        stats = test_forge.get_stats()
        print(f"  验证成功!")
        print(f"  项目根目录: {test_forge.project_root}")
        print(f"  工作区: {test_forge.workspace}")
    except Exception as e:
        print(f"  验证失败: {e}")
        return {"success": False, "error": str(e)}

    print()
    print("=" * 60)
    print("安装完成!")
    print("=" * 60)
    print()
    print("[使用方法]")
    print(f"  1. 在代码中导入: from skill_forge import SkillForge")
    print(f"  2. 创建实例: forge = SkillForge()")
    print(f"  3. 运行示例: python {example_file}")
    print()
    print("[配置文件]")
    print(f"  位置: {config_file}")
    print(f"  可修改: 工作区路径、作者名称等")
    print()

    return {
        "success": True,
        "target_dir": str(target),
        "config_file": str(config_file),
        "example_file": str(example_file)
    }


def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(description="安装 Skill Forge")
    parser.add_argument("--target", "-t", help="目标目录", default=None)
    parser.add_argument("--verbose", "-v", action="store_true", help="详细输出")

    args = parser.parse_args()

    result = install_skill_forge(args.target)

    return 0 if result["success"] else 1


if __name__ == "__main__":
    exit(main())
