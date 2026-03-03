#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Skill Forge - 生产就绪版本
> 为分享给其他 CC 而准备
> 修复所有已知安全和隐私问题
> 跨平台兼容
> 向后兼容

版本: 1.0.0-release
兼容: Python 3.7+
平台: Windows, Linux, macOS
"""

import os
import sys
import json
import re
import hashlib
import platform
import tempfile
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional, Union, Tuple
from dataclasses import dataclass, field


# ==================== 配置 ====================

class Config:
    """配置管理"""

    DEFAULT_CONFIG = {
        "workspace": "skills",
        "history_enabled": True,
        "history_encrypted": True,
        "max_file_size_mb": 10,
        "max_history_entries": 1000,
        "safe_mode": True,  # 生产模式：隐藏敏感信息
        "author": "Claude",
        "version": "1.0.0"
    }


# ==================== 安全验证器 ====================

class SecurityValidator:
    """安全验证器 - 生产版"""

    # 保留名称
    RESERVED_NAMES = [
        "CON", "PRN", "AUX", "NUL",
        "COM1", "COM2", "COM3", "COM4", "COM5", "COM6", "COM7", "COM8", "COM9",
        "LPT1", "LPT2", "LPT3", "LPT4", "LPT5", "LPT6", "LPT7", "LPT8", "LPT9",
        "CLOCK$", "CONFIG$", "AUX$", "NUL$", "EOF$", "IN$", "MST$", "KEY$",
    ]

    # 命令注入模式
    COMMAND_INJECTION_PATTERNS = [
        r'\$\(',  # $(command)
        r'`',     # `command`
        r';',     # command separator
        r'\|',    # pipe
        r'&',     # command separator
        r'\n',    # newline
        r'\r',    # carriage return
    ]

    # 敏感路径
    SENSITIVE_PATH_PATTERNS = [
        r'[/\\]\.ssh',
        r'[/\\]\.gnupg',
        r'[/\\]etc[/\\]passwd',
        r'[/\\]etc[/\\]shadow',
        r'[/\\]root[/\\]',
        r'Windows[/\\]System32[/\\]config',
    ]

    @staticmethod
    def validate_path(path: Union[str, Path], allowed_base: Path) -> Tuple[bool, str]:
        """验证路径安全性"""
        try:
            p = Path(path)
            resolved = p.expanduser().resolve()
            base = allowed_base.resolve()

            # 检查1: 必须在基础目录内
            try:
                resolved.relative_to(base)
            except ValueError:
                return False, "路径超出允许范围"

            # 检查2: 不能有 ..
            if '..' in p.parts:
                return False, "路径包含向上遍历"

            # 检查3: 敏感路径
            path_str = str(resolved).replace('\\', '/')
            for pattern in SecurityValidator.SENSITIVE_PATH_PATTERNS:
                if re.search(pattern, path_str, re.IGNORECASE):
                    return False, f"访问敏感路径"

            return True, "路径安全"
        except Exception as e:
            return False, f"路径验证失败"

    @staticmethod
    def validate_filename(name: str) -> Tuple[bool, str]:
        """验证文件名安全性"""
        # 检查1: 长度
        if len(name) > 255:
            return False, "文件名过长"

        # 检查2: 危险字符
        dangerous = ['<', '>', ':', '"', '/', '\\', '|', '?', '*', '\0', '\n', '\r']
        for char in dangerous:
            if char in name:
                return False, f"包含危险字符"

        # 检查3: 保留名称
        name_upper = name.upper().split('.')[0]
        if name_upper in SecurityValidator.RESERVED_NAMES:
            return False, f"保留名称: {name_upper}"

        # 检查4: 命令注入
        for pattern in SecurityValidator.COMMAND_INJECTION_PATTERNS:
            if re.search(pattern, name):
                return False, "包含命令注入"

        # 检查5: Unicode 欺骗
        normalized = re.sub(r'[\u2000-\u200F\u202A-\u202E\u2060-\u206F]', '', name)
        if len(normalized) != len(name):
            return False, "包含欺骗字符"

        return True, "文件名安全"

    @staticmethod
    def sanitize_error_message(message: str, safe_mode: bool = True) -> str:
        """清理错误消息（生产模式隐藏路径）"""
        if not safe_mode:
            return message

        # 移除路径信息
        sanitized = re.sub(r'[A-Z]:[/\\].*?:', '<PATH>:', message)
        sanitized = re.sub(r'/[/\\].*?:', '<PATH>:', sanitized)
        sanitized = re.sub(r'\\\\.*?\\\\', '<PATH>:', sanitized)

        return sanitized


# ==================== 加密历史记录 ====================

class SecureHistory:
    """
    加密的历史记录管理

    安全说明:
    - 如果未提供密钥，将生成随机密钥并保存到 .key 文件
    - 加密使用简单 XOR（零依赖），仅用于防止 casual snooping
    - 高安全需求应使用专业加密工具或设置强密钥
    """

    def __init__(self, history_file: Path, key: bytes = None, auto_generate_key: bool = True):
        self.history_file = history_file

        if key:
            # 用户提供了密钥
            self.key = key
        elif auto_generate_key:
            # 自动生成并保存密钥
            self.key = self._get_or_generate_key()
        else:
            # 不使用加密
            self.key = None

    def add_entry(self, entry: Dict):
        """添加历史条目（加密存储）"""
        self.history_file.parent.mkdir(parents=True, exist_ok=True)

        # 加载现有历史
        history = []
        if self.history_file.exists():
            try:
                content = self.history_file.read_text()
                if self.key and content.strip():
                    history = json.loads(self._decrypt(content))
                else:
                    history = json.loads(content)
            except:
                history = []

        # 添加新条目
        entry['timestamp'] = datetime.now().isoformat()
        entry['hash'] = hashlib.sha256(json.dumps(entry, sort_keys=True).encode()).hexdigest()[:16]
        history.append(entry)

        # 限制历史大小
        if len(history) > Config.DEFAULT_CONFIG["max_history_entries"]:
            history = history[-Config.DEFAULT_CONFIG["max_history_entries"]:]

        # 保存（加密或明文）
        content = json.dumps(history, ensure_ascii=False)
        if self.key:
            content = self._encrypt(content)
        self.history_file.write_text(content)

    def _get_or_generate_key(self) -> bytes:
        """获取或生成加密密钥"""
        key_file = self.history_file.parent / ".key"

        # 尝试加载现有密钥
        if key_file.exists():
            try:
                return key_file.read_bytes()
            except:
                pass

        # 生成新密钥
        import secrets
        new_key = secrets.token_bytes(32)

        # 保存密钥
        key_file.parent.mkdir(parents=True, exist_ok=True)
        key_file.write_bytes(new_key)

        return new_key

    def _encrypt(self, plaintext: str) -> str:
        """
        简单的加密（生产环境应使用更强的加密）

        警告: XOR 加密仅用于防止 casual snooping
        不适用于保护敏感数据
        """
        if not self.key:
            return plaintext  # 不加密

        # 使用 XOR + Base64（简单加密，实际应使用 cryptography 库）
        from base64 import b64encode
        key_bytes = self.key
        iv = b'SkillForgeIV'

        cipher = []
        for i, char in enumerate(plaintext.encode('utf-8')):
            key_byte = key_bytes[i % len(key_bytes)]
            cipher.append(char ^ key_byte)

        return b64encode(iv + bytes(cipher)).decode('ascii')

    def _decrypt(self, ciphertext: str) -> str:
        """解密"""
        if not self.key:
            return ciphertext  # 未加密

        from base64 import b64decode
        key_bytes = self.key
        data = b64decode(ciphertext)
        iv = data[:12]
        cipher = data[12:]

        plain = []
        for i, byte in enumerate(cipher):
            key_byte = key_bytes[i % len(key_bytes)]
            plain.append(byte ^ key_byte)

        return bytes(plain).decode('utf-8')


# ==================== 安全技能工厂 ====================

class SafeSkillForge:
    """
    安全技能工厂 - 生产版

    特性：
    - 加密历史记录
    - 文件大小限制
    - 错误消息清理
    - 跨平台兼容
    - 向后兼容
    """

    def __init__(self,
                 workspace: Union[str, Path] = None,
                 config_file: Union[str, Path] = None,
                 safe_mode: bool = True):
        """
        初始化

        Args:
            workspace: 工作区路径
            config_file: 配置文件路径
            safe_mode: 安全模式（隐藏路径信息）
        """
        self.safe_mode = safe_mode
        self.validator = SecurityValidator()
        self.config = Config.DEFAULT_CONFIG.copy()

        # 加载配置
        if config_file:
            self._load_config(config_file)

        # 设置工作区
        if workspace:
            self.workspace = Path(workspace).resolve()
        else:
            self.workspace = Path(self.config["workspace"]).resolve()

        # 验证工作区
        self._validate_workspace()

        # 历史记录
        env_key = os.environ.get("SKILL_FORGE_KEY", "").encode()
        if env_key:
            # 使用环境变量中的密钥
            self.history = SecureHistory(
                self.workspace / ".skillforge" / "history.enc",
                key=env_key,
                auto_generate_key=False
            )
        elif self.config.get("history_encrypted", True):
            # 自动生成密钥
            self.history = SecureHistory(
                self.workspace / ".skillforge" / "history.enc",
                key=None,
                auto_generate_key=True
            )
        else:
            # 不使用加密
            self.history = SecureHistory(
                self.workspace / ".skillforge" / "history.enc",
                key=None,
                auto_generate_key=False
            )

    def _validate_workspace(self):
        """验证工作区"""
        if not self.workspace.exists():
            self.workspace.mkdir(parents=True, exist_ok=True)

        # 检查磁盘空间
        try:
            import shutil
            free_gb = shutil.disk_usage(self.workspace).free / (1024**3)
            if free_gb < 1:
                raise OSError(f"磁盘空间不足: {free_gb:.2f}GB 可用")
        except Exception as e:
            if self.safe_mode:
                print(f"[警告] 磁盘空间检查失败: {e}")

    def forge_skill(self, name: str, description: str, category: str = "utility") -> Dict:
        """
        安全地创建技能

        安全措施：
        1. 文件名验证
        2. 路径验证
        3. 文件大小限制
        4. 加密历史记录
        """
        # 验证1: 文件名
        is_safe, msg = self.validator.validate_filename(name)
        if not is_safe:
            return {"success": False, "error": f"文件名验证失败: {msg}"}

        # 验证2: 路径
        skill_dir = self.workspace / name
        is_safe, msg = self.validator.validate_path(skill_dir, self.workspace)
        if not is_safe:
            return {"success": False, "error": f"路径验证失败: {msg}"}

        # 创建技能
        try:
            skill_dir.mkdir(exist_ok=True)

            # 生成文件（带大小检查）
            self._create_skill_files(skill_dir, name, description, category)

            # 记录加密历史
            self.history.add_entry({
                "action": "forge",
                "skill": name,
                "category": category
            })

            return {
                "success": True,
                "skill_name": name,
                "path": self._sanitize_path(str(skill_dir)) if self.safe_mode else str(skill_dir),
                "files": ["skill.py", "skill.json", "README.md", "test_skill.py"]
            }

        except Exception as e:
            error_msg = self.validator.sanitize_error_message(str(e), self.safe_mode)
            return {"success": False, "error": error_msg}

    def _create_skill_files(self, skill_dir: Path, name: str, description: str, category: str):
        """创建技能文件（带大小检查）"""

        # skill.py
        skill_py = skill_dir / "skill.py"
        content = self._generate_skill_py(name, description, category)
        self._write_file_safe(skill_py, content)

        # skill.json
        skill_json = skill_dir / "skill.json"
        metadata = self._generate_skill_json(name, description, category)
        self._write_file_safe(skill_json, json.dumps(metadata, ensure_ascii=False, indent=2))

        # README.md
        readme = skill_dir / "README.md"
        readme_content = f"""# {name}

{description}

## 基本信息

- **版本**: 1.0.0
- **类型**: {category}
- **创建时间**: {datetime.now().strftime("%Y-%m-%d")}

## 使用

```python
from {name}.skill import {self._to_class_name(name)}
skill = {self._to_class_name(name)}()
```
"""
        self._write_file_safe(readme, readme_content)

        # test_skill.py
        test_py = skill_dir / "test_skill.py"
        test_content = f"""#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import unittest
import sys
sys.path.insert(0, '..')
from {name}.skill import {self._to_class_name(name)}

class Test{self._to_class_name(name)}(unittest.TestCase):
    def test_init(self):
        skill = {self._to_class_name(name)}()
        self.assertEqual(skill.name, "{name}")

if __name__ == "__main__":
    unittest.main()
"""
        self._write_file_safe(test_py, test_content)

    def _write_file_safe(self, path: Path, content: str):
        """安全写入文件（带大小检查）"""
        # 检查大小
        content_size = len(content.encode('utf-8')) / (1024 * 1024)  # MB
        max_size = self.config.get("max_file_size_mb", 10)

        if content_size > max_size:
            raise ValueError(f"文件过大: {content_size:.2f}MB > {max_size}MB")

        # 验证路径
        is_safe, msg = self.validator.validate_path(path, self.workspace)
        if not is_safe:
            raise ValueError(f"不安全的文件路径: {msg}")

        # 写入
        path.write_text(content, encoding='utf-8')

    def _sanitize_path(self, path: str) -> str:
        """清理路径（生产模式）"""
        if not self.safe_mode:
            return path

        # 替换用户名等敏感信息
        import os
        username = os.environ.get("USERNAME", os.environ.get("USER", "user"))
        home = str(Path.home())

        sanitized = path.replace(home, "~")
        sanitized = sanitized.replace(f"\\Users\\{username}", "~")  # Windows
        sanitized = sanitized.replace(f"/users/{username}", "~")  # Linux/Mac

        return sanitized

    def _generate_skill_py(self, name: str, description: str, category: str) -> str:
        """生成 skill.py"""
        return f'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
{name} - {description}
"""

class {self._to_class_name(name)}:
    def __init__(self):
        self.name = "{name}"
        self.description = "{description}"

    def get_info(self):
        return {{"name": self.name, "description": self.description}}
'''

    def _generate_skill_json(self, name: str, description: str, category: str) -> Dict:
        """生成 skill.json"""
        return {
            "name": name,
            "version": "1.0.0",
            "description": description,
            "category": category,
            "author": self.config.get("author", "Claude"),
            "created": datetime.now().strftime("%Y-%m-%d"),
            "capabilities": [],
            "dependencies": []
        }

    def _to_class_name(self, name: str) -> str:
        """转类名"""
        return ''.join(word.capitalize() for word in name.split('_'))

    def _load_config(self, config_file: Union[str, Path]):
        """加载配置文件"""
        config_path = Path(config_file)
        if config_path.exists():
            with open(config_path, 'r', encoding='utf-8') as f:
                self.config.update(json.load(f))


# ==================== 兼容性检查 ====================

def check_compatibility():
    """检查运行环境兼容性"""
    print("="*60)
    print(" Skill Forge - 兼容性检查")
    print("="*60)

    # Python 版本
    py_version = sys.version_info
    print(f"\nPython 版本: {py_version.major}.{py_version.minor}.{py_version.micro}")

    if py_version < (3, 7):
        print("[FAIL] 需要 Python 3.7+")
        return False
    else:
        print("[OK] Python 版本兼容")

    # 平台
    print(f"\n操作系统: {platform.system()}")
    print(f"架构: {platform.machine()}")

    # 依赖检查
    print("\n依赖检查:")
    deps = ["pathlib", "json", "dataclasses", "typing", "re", "datetime"]
    all_ok = True
    for dep in deps:
        try:
            __import__(dep)
            print(f"  [OK] {dep}")
        except ImportError:
            print(f"  [FAIL] {dep}")
            all_ok = False

    if all_ok:
        print("\n[OK] 环境检查通过，可以运行 Skill Forge")
    else:
        print("\n[FAIL] 环境检查失败")

    return all_ok


# ==================== 主函数 ====================

def main():
    """主函数"""
    print("="*60)
    print(" Skill Forge - 生产版 v1.0.0")
    print("="*60)
    print()
    print("特性:")
    print("  - 加密历史记录")
    print("  - 文件大小限制")
    print("  - 路径遍历保护")
    print("  - 命令注入防护")
    print("  - 错误消息清理")
    print("  - 跨平台兼容")
    print()

    # 兼容性检查
    if not check_compatibility():
        return 1

    # 创建技能工厂
    forge = SafeSkillForge(safe_mode=True)

    # 示例：创建技能
    print("\n示例: 创建安全技能")
    result = forge.forge_skill(
        name="example_skill",
        description="示例技能",
        category="utility"
    )

    if result["success"]:
        print(f"  [OK] 创建成功: {result['skill_name']}")
        print(f"  路径: {result['path']}")
        print(f"  文件: {', '.join(result['files'])}")
    else:
        print(f"  [FAIL] {result['error']}")

    return 0


if __name__ == "__main__":
    exit(main())
