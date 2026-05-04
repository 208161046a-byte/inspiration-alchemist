from fastapi import APIRouter, HTTPException
from typing import Dict, List

router = APIRouter()

# 模拟图谱数据存储(生产环境应使用数据库)
graph_store: Dict[str, Dict] = {}


@router.get("/{graph_id}")
async def get_graph(graph_id: str):
    """
    获取叙事图谱

    Args:
        graph_id: 图谱ID

    Returns:
        完整的叙事图谱数据
    """
    if graph_id not in graph_store:
        raise HTTPException(status_code=404, detail="图谱不存在")

    return graph_store[graph_id]


@router.post("/{graph_id}/branch")
async def add_branch(graph_id: str, branch_data: Dict):
    """
    添加新分支

    Args:
        graph_id: 图谱ID
        branch_data: 分支数据

    Returns:
        更新后的图谱
    """
    if graph_id not in graph_store:
        raise HTTPException(status_code=404, detail="图谱不存在")

    # TODO: 实现分支添加逻辑
    graph = graph_store[graph_id]
    graph["branches"].append(branch_data)

    return {"message": "分支添加成功", "graph": graph}


@router.get("/{graph_id}/export")
async def export_graph(graph_id: str, format: str = "json"):
    """
    导出图谱

    Args:
        graph_id: 图谱ID
        format: 导出格式 (json/yaml/markdown)

    Returns:
        导出的文件内容
    """
    if graph_id not in graph_store:
        raise HTTPException(status_code=404, detail="图谱不存在")

    graph = graph_store[graph_id]

    if format == "json":
        return graph
    else:
        raise HTTPException(status_code=400, detail=f"不支持的格式: {format}")
