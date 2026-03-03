@echo off
REM Skill Forge - GitHub 上传脚本 (Windows)
REM 使用方法：双击运行，按提示输入信息

echo ==========================================
echo   Skill Forge - GitHub 上传工具
echo ==========================================
echo.

REM 自动获取脚本所在目录
cd /d "%~dp0"

REM 检查 Git 是否安装
git --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到 Git，请先安装 Git
    echo 下载地址: https://git-scm.com/downloads
    pause
    exit /b 1
)

echo [检测] Git 已安装
echo.

echo [1/6] 初始化 Git 仓库...
git init
echo.

echo [2/6] 配置用户信息...
set /p NAME="请输入你的名字: "
set /p EMAIL="请输入你的邮箱: "
git config user.name "%NAME%"
git config user.email "%EMAIL%"
echo.

echo [3/6] 添加文件到 Git...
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
echo.

echo [4/6] 创建初始提交...
git commit -m "Initial release: Skill Forge v1.0.0 - Secure skill creation meta-tool"
echo.

echo [5/6] 连接到 GitHub 仓库...
set /p REPO="请输入你的 GitHub 仓库地址 (例如: https://github.com/username/skill-forge.git): "
git remote add origin %REPO%
git branch -M main
echo.

echo [6/6] 推送到 GitHub...
echo 注意：如果使用密码认证，GitHub 现在需要使用 Personal Access Token
echo 获取方式: GitHub Settings -^> Developer settings -^> Personal access tokens
echo.
git push -u origin main
echo.

echo ==========================================
echo   上传完成！
echo ==========================================
echo.
echo 仓库地址: %REPO%
echo.
pause
