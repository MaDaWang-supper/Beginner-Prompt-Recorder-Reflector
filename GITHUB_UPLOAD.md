# GitHub 上传指南

## 前提条件

1. 已安装 Git：https://git-scm.com/downloads
2. 已注册 GitHub 账号：https://github.com
3. 已配置 Git 用户信息（如未配置，执行以下命令）：
   ```bash
   git config --global user.name "你的用户名"
   git config --global user.email "你的邮箱"
   ```

## 上传步骤

### 第一步：在 GitHub 创建仓库

1. 登录 GitHub
2. 点击右上角 **"+"** → **"New repository"**
3. 填写仓库信息：
   - **Repository name**: `prompt-optimizer`
   - **Description**: `一个用于记录和优化AI提示词的桌面应用程序`
   - **Public** 或 **Private**（根据需要选择）
   - **不要**勾选 "Add a README file"（我们已经有了）
4. 点击 **"Create repository"**

### 第二步：初始化本地仓库并上传

打开命令行（CMD/PowerShell/Git Bash），进入项目目录：

```bash
# 进入项目目录
cd "d:\桌面\ai创造\优化对比提示词\prompt-optimizer"

# 初始化 Git 仓库
git init

# 添加所有文件到暂存区
git add .

# 提交
git commit -m "Initial commit: 提示词优化记录工具 v1.3.0"

# 设置主分支名称
git branch -M main

# 添加远程仓库（替换 YOUR_USERNAME 为你的 GitHub 用户名）
git remote add origin https://github.com/YOUR_USERNAME/prompt-optimizer.git

# 推送到 GitHub
git push -u origin main
```

### 第三步：创建 Release（可选）

1. 在 GitHub 仓库页面，点击 **"Releases"**
2. 点击 **"Create a new release"**
3. 填写信息：
   - **Tag version**: `v1.3.0`
   - **Release title**: `v1.3.0 - 极简现代风格`
   - **Description**: 填写更新内容
4. 如果有打包好的 `.exe` 文件，可以拖拽上传到 **"Attach binaries"**
5. 点击 **"Publish release"**

---

## 后续更新流程

当你修改了代码后，使用以下命令更新：

```bash
# 添加修改的文件
git add .

# 提交
git commit -m "描述你的修改"

# 推送
git push
```

---

## 常见问题

### Q: 推送时提示权限错误？

A: 可能需要配置 GitHub 访问令牌：
1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. 生成新 token，勾选 `repo` 权限
3. 使用 token 作为密码

### Q: 如何忽略某些文件？

A: 编辑 `.gitignore` 文件，添加要忽略的文件或目录

### Q: 如何克隆仓库到其他电脑？

A: 
```bash
git clone https://github.com/YOUR_USERNAME/prompt-optimizer.git
cd prompt-optimizer
pip install -r requirements.txt
python main.py
```
