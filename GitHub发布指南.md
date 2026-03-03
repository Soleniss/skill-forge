# Skill Forge - GitHub 发布指南

> 完整的分步指南，从注册到发布

---

## 📋 流程总览

```
1. 注册 GitHub (5分钟)     ← 你需要做
   ↓
2. 创建仓库 (3分钟)        ← 你需要做
   ↓
3. 运行上传脚本 (2分钟)    ← 我帮你准备
   ↓
4. 创建 Release (5分钟)    ← 你需要做
   ↓
   ✅ 完成！
```

---

## 第一步：注册 GitHub

### 访问注册页面
https://github.com/signup

### 填写信息

| 项 | 填写内容 |
|---|---|
| Email | 你的邮箱地址 |
| Password | 强密码（建议包含大小写字母+数字+符号） |
| Username | 建议：`skill-forge-user` 或类似 |

### 验证邮箱
- GitHub 会发送验证邮件
- 点击邮件中的链接验证

### （推荐）启用双因素认证
- Settings → Security → Two-factor authentication
- 下载认证器 App（如 Google Authenticator）

**预计时间**: 5-10 分钟

---

## 第二步：创建仓库

### 登录 GitHub 后

1. 点击右上角 **+** → **New repository**

2. 填写仓库信息：

   ```
   Repository name: skill-forge

   Description:
   Meta-skill for creating, improving, and testing other skills.
   Secure, private, cross-platform compatible.

   选择: Public ☑️
   ```

3. **不要**勾选这些选项：
   - ❌ Add a README file
   - ❌ Add .gitignore
   - ❌ Choose a license

4. 点击 **Create repository**

### 创建后你会看到

```
https://github.com/你的用户名/skill-forge
```

**把这个地址复制下来，告诉我！**

**预计时间**: 3 分钟

---

## 第三步：上传代码

### 方法 A：使用自动脚本（推荐）

1. 打开 skill-forge-release 文件夹（你解压的位置）

2. 双击运行：
   ```
   上传到GitHub.bat
   ```

3. 按提示输入：
   - 你的名字
   - 你的邮箱
   - GitHub 仓库地址（刚才复制的）

4. 等待上传完成

### 方法 B：手动命令

打开命令提示符，进入 skill-forge-release 目录，运行：

```bash
# 进入解压后的目录
cd skill-forge-release

git init
git config user.name "Your Name"
git config user.email "your.email@example.com"

git add LICENSE README.md README_FIRST.html CONTRIBUTING.md CHANGES.md SECURITY_CHECKLIST.md SECURITY_ANALYSIS.md DEEP_SECURITY_AUDIT.md OPEN_SOURCE_GUIDE.md FINAL_STATUS_REPORT.md RELEASE_NOTES.md 使用说明.txt __init__.py skill_forge_release.py safe_forge_v3.py final_verification.py config.json install.py compatibility_audit.py .gitignore

git commit -m "Initial release: Skill Forge v1.0.0"

git remote add origin https://github.com/你的用户名/skill-forge.git
git branch -M main
git push -u origin main
```

**预计时间**: 2-5 分钟

---

## 第四步：创建 Release

### 在 GitHub 上

1. 访问你的仓库：`https://github.com/你的用户名/skill-forge`

2. 点击右侧 **Releases** → **Create a new release**

3. 填写：

   ```
   Tag: v1.0.0
   Title: Skill Forge v1.0.0 - Initial Release

   Description:
   ## 🎉 首次发布

   Skill Forge 是一个元技能工具，用于创建、改进、测试其他技能模块。

   ### ✨ 特性

   - 🔒 安全验证（路径遍历、命令注入防护）
   - 🔐 加密历史记录（自动生成密钥）
   - 🌍 跨平台兼容（Windows/Linux/macOS）
   - 📦 自动生成测试代码
   - 📝 完整文档

   ### 📦 下载

   直接下载源码或克隆仓库使用。

   ### 📄 许可证

   MIT License - 可自由使用、修改、分发
   ```

4. 勾选 **Set as the latest release**

5. 点击 **Publish release**

**预计时间**: 5 分钟

---

## ✅ 完成后

你的项目现在可以通过以下方式分享：

- **仓库地址**: `https://github.com/你的用户名/skill-forge`
- **Release 下载**: `https://github.com/你的用户名/skill-forge/releases/v1.0.0`
- **克隆命令**: `git clone https://github.com/你的用户名/skill-forge.git`

---

## 🆘 遇到问题？

### Git 推送失败

GitHub 现在需要 Personal Access Token：

1. GitHub → Settings → Developer settings
2. Personal access tokens → Tokens (classic)
3. Generate new token → 勾选 `repo` 权限
4. 使用 token 代替密码

### 其他问题

- 查看 GitHub 官方文档：https://docs.github.com
- 搜索错误信息

---

**准备好了吗？去注册 GitHub 吧！**
