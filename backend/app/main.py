from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from .api.v1 import api_router
from .core.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时执行
    print("=" * 50)
    print("灵感炼金士 - 多Agent创意孵化系统")
    print("=" * 50)
    print(f"运行模式: {'模拟模式' if settings.MOCK_MODE else '生产模式'}")
    print(f"后端端口: {settings.BACKEND_PORT}")
    print("=" * 50)
    yield
    # 关闭时执行


app = FastAPI(
    title="灵感炼金士 API",
    description="多Agent协作的创意孵化系统,为独立游戏开发者与小说作者生成高一致性的世界观与叙事蓝图",
    version="1.0.0",
    lifespan=lifespan
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应限制具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "欢迎使用灵感炼金士",
        "docs": "/docs",
        "version": "1.0.0"
    }


@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "backend.app.main:app",
        host="0.0.0.0",
        port=settings.BACKEND_PORT,
        reload=True
    )
