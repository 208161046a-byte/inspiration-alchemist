from fastapi import APIRouter
from .endpoints import creation, graph, characters

api_router = APIRouter()

api_router.include_router(creation.router, prefix="/creation", tags=["创意生成"])
api_router.include_router(graph.router, prefix="/graph", tags=["叙事图谱"])
api_router.include_router(characters.router, prefix="/characters", tags=["角色管理"])
