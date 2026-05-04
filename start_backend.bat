@echo off
echo ========================================
echo 灵感炼金士 - 后端服务
echo ========================================
echo.
cd /d %~dp0
echo 正在启动FastAPI服务器...
echo 访问地址: http://localhost:8000
echo API文档: http://localhost:8000/docs
echo.
python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload
pause
