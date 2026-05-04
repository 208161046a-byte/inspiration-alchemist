from fastapi import APIRouter, HTTPException
from typing import Dict, List

router = APIRouter()

# 模拟角色数据存储
character_store: Dict[str, Dict] = {}


@router.get("/{character_id}")
async def get_character(character_id: str):
    """
    获取角色详情

    Args:
        character_id: 角色ID

    Returns:
        角色完整信息
    """
    if character_id not in character_store:
        raise HTTPException(status_code=404, detail="角色不存在")

    return character_store[character_id]


@router.post("/{character_id}/decision")
async def record_decision(character_id: str, decision_data: Dict):
    """
    记录角色决策

    Args:
        character_id: 角色ID
        decision_data: 决策数据

    Returns:
        更新后的角色信息
    """
    if character_id not in character_store:
        raise HTTPException(status_code=404, detail="角色不存在")

    # TODO: 实现决策记录逻辑
    character = character_store[character_id]
    if "decisions" not in character:
        character["decisions"] = []

    character["decisions"].append(decision_data)

    return {"message": "决策记录成功", "character": character}
