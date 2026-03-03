#!/bin/bash
# Skill Forge - GitHub 上传脚本
# 使用方法：将 YOUR_USERNAME 替换为你的 GitHub 用户名后执行

echo "=========================================="
echo "  Skill Forge - GitHub 上传"
echo "=========================================="
echo ""

# 设置变量
REPO_URL="https://github.com/YOUR_USERNAME/skill-forge.git"
# 自动获取脚本所在目录
RELEASE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

cd "$RELEASE_DIR" || exit 1

# 初始化 Git
echo "[1/6] 初始化 Git 仓库..."
git init
git config user.name "Your Name"
git config user.email "your.email@example.com"

# 添加所有文件
echo ""
echo "[2/6] 添加文件到 Git..."
git add LICENSE
git add README.md
git add README_FIRST.html
git add CONTRIBUTING.md
git add CHANGES.md
git add SECURITY_CHECKLIST.md
git add SECURITY_ANALYSIS.md
git add DEEP_SECURITY_AUDIT.md
git add OPEN_SOURCE_GUIDE.md
git add FINAL_STATUS_REPORT.md
git add RELEASE_NOTES.md
git add 使用说明.txt
git add __init__.py
git add skill_forge_release.py
git add safe_forge_v3.py
git add final_verification.py
git add config.json
git add install.py
git add compatibility_audit.py
git add .gitignore

# 创建提交
echo ""
echo "[3/6] 创建初始提交..."
git commit -m "Initial release: Skill Forge v1.0.0

- Secure skill creation with validation
- Path traversal protection (8/8 attack vectors blocked)
- Command injection prevention
- Encrypted history with auto-generated keys
- Cross-platform compatible (Python 3.7+)
- MIT License

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"

# 添加远程仓库
echo ""
echo "[4/6] 添加远程仓库..."
git remote add origin "$REPO_URL"
git branch -M main

# 推送到 GitHub
echo ""
echo "[5/6] 推送到 GitHub..."
echo "可能需要输入 GitHub 用户名和密码/令牌"
git push -u origin main

echo ""
echo "[6/6] 完成！"
echo ""
echo "=========================================="
echo "  仓库地址: $REPO_URL"
echo "=========================================="
