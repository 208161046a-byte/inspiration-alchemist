from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
import uuid

from ....agents.master_agent import MasterAgent

router = APIRouter()

# 存储生成中的任务(生产环境应使用数据库或Redis)
generation_tasks: Dict[str, Dict] = {}


class CreationRequest(BaseModel):
    """创意生成请求"""
    core_concept: str
    options: Optional[Dict[str, Any]] = None


class CreationResponse(BaseModel):
    """创意生成响应"""
    task_id: str
    status: str
    message: str


@router.post("/start", response_model=CreationResponse)
async def start_creation(request: CreationRequest):
    """
    开始新的创意孵化流程

    Args:
        request: 包含核心意象的请求

    Returns:
        任务ID和状态
    """
    task_id = f"task_{uuid.uuid4().hex[:8]}"

    # 异步启动生成任务
    generation_tasks[task_id] = {
        "status": "processing",
        "core_concept": request.core_concept,
        "result": None
    }

    try:
        master_agent = MasterAgent()
        result = await master_agent.process({
            "core_concept": request.core_concept
        })

        generation_tasks[task_id]["status"] = "completed"
        generation_tasks[task_id]["result"] = result

        return CreationResponse(
            task_id=task_id,
            status="completed",
            message="创意孵化完成"
        )

    except Exception as e:
        generation_tasks[task_id]["status"] = "failed"
        generation_tasks[task_id]["error"] = str(e)

        raise HTTPException(status_code=500, detail=f"生成失败: {str(e)}")


@router.get("/{task_id}/status")
async def get_creation_status(task_id: str):
    """
    查询生成进度

    Args:
        task_id: 任务ID

    Returns:
        任务状态和结果
    """
    if task_id not in generation_tasks:
        raise HTTPException(status_code=404, detail="任务不存在")

    task = generation_tasks[task_id]

    return {
        "task_id": task_id,
        "status": task["status"],
        "core_concept": task.get("core_concept"),
        "result": task.get("result")
    }
