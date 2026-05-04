# 上传到GitHub指南

## 步骤1: 在GitHub上创建新仓库

1. 访问 https://github.com/new
2. 填写以下信息:
   - **Repository name**: `inspiration-alchemist` (或你喜欢的名字)
   - **Description**: `多Agent创意孵化系统 - 为独立游戏开发者与小说作者生成高一致性的世界观与叙事蓝图`
   - **Visibility**: Public (公开) 或 Private (私有)
   - ⚠️ **不要**勾选 "Initialize this repository with a README"
3. 点击 "Create repository"

## 步骤2: 获取仓库URL

创建后会显示类似这样的URL:
```
https://github.com/你的用户名/inspiration-alchemist.git
```

## 步骤3: 关联远程仓库并推送

在终端中运行以下命令(替换为你的实际URL):

```bash
cd d:\mimo_test

# 添加远程仓库(替换下面的URL为你的GitHub仓库地址)
git remote add origin https://github.com/你的用户名/inspiration-alchemist.git

# 推送到GitHub
git branch -M main
git push -u origin main
```

## 步骤4: 验证上传

1. 刷新你的GitHub仓库页面
2. 确认所有文件已上传
3. 检查README.md是否正确显示

## 可选: 配置Git用户信息

如果这是你第一次使用Git,可能需要设置用户信息:

```bash
git config --global user.name "你的名字"
git config --global user.email "你的邮箱@example.com"
```

## 常见问题

### Q: 提示需要登录?
A: GitHub现在推荐使用Personal Access Token:
1. 访问 https://github.com/settings/tokens
2. 生成新token (选择repo权限)
3. 使用token作为密码

### Q: 文件大小限制?
A: GitHub单个文件限制为100MB,本项目远小于此限制。

### Q: 如何更新代码?
A: 修改后运行:
```bash
git add .
git commit -m "描述你的更改"
git push
```

## 推荐: 添加GitHub Pages(可选)

如果想在线展示前端界面:

1. 在GitHub仓库页面,进入 Settings → Pages
2. Source 选择 "main" 分支和 "/frontend" 文件夹
3. 点击 Save
4. 几分钟后访问 `https://你的用户名.github.io/inspiration-alchemist`

---

**完成后**,你的项目将可以通过以下URL访问:
```
https://github.com/你的用户名/inspiration-alchemist
```

祝你上传顺利! 🚀
