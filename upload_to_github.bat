@echo off
chcp 65001 >nul
echo ========================================
echo 灵感炼金士 - GitHub上传助手
echo ========================================
echo.
echo 请按照以下步骤操作:
echo.
echo 1. 访问 https://github.com/new 创建新仓库
echo 2. 仓库名称建议: inspiration-alchemist
echo 3. 不要勾选 "Initialize with README"
echo 4. 点击 "Create repository"
echo.
echo ========================================
echo.

set /p GITHUB_URL="请输入你的GitHub仓库URL (例如: https://github.com/用户名/仓库名.git): "

if "%GITHUB_URL%"=="" (
    echo 错误: URL不能为空
    pause
    exit /b 1
)

echo.
echo 正在添加远程仓库...
git remote add origin %GITHUB_URL%

if errorlevel 1 (
    echo.
    echo 错误: 添加远程仓库失败
    echo 可能原因: 远程仓库已存在
    echo.
    echo 是否要删除旧的remote并重新添加? (Y/N)
    set /p CONFIRM=""
    if /i "%CONFIRM%"=="Y" (
        git remote remove origin
        git remote add origin %GITHUB_URL%
    ) else (
        pause
        exit /b 1
    )
)

echo.
echo 正在推送到GitHub...
git branch -M main
git push -u origin main

if errorlevel 1 (
    echo.
    echo 推送失败! 可能的原因:
    echo 1. 需要登录 - 请使用Personal Access Token
    echo 2. 仓库不存在 - 请确认URL正确
    echo 3. 网络问题 - 请检查网络连接
    echo.
    echo 获取Personal Access Token:
    echo 访问 https://github.com/settings/tokens
    echo.
) else (
    echo.
    echo ========================================
    echo ✓ 上传成功!
    echo ========================================
    echo.
    echo 你的项目现已上传到:
    echo %GITHUB_URL:.git=%
    echo.
)

pause
