from pydantic import BaseModel, Field
from typing import Dict, List, Optional
from datetime import datetime


class WorldConstraint(BaseModel):
    """世界观约束"""
    constraint_type: str = Field(..., description="约束类型: energy/knowledge/technology/social")
    severity: float = Field(..., ge=0, le=10, description="严重程度 0-10")
    description: str = Field(..., description="约束描述")
    implications: List[str] = Field(default_factory=list, description="影响范围")


class WorldState(BaseModel):
    """世界状态"""
    world_id: str = Field(..., description="世界ID")
    core_concept: str = Field(..., description="核心意象")
    environment: Dict[str, str] = Field(default_factory=dict, description="环境特征")
    resources: Dict[str, str] = Field(default_factory=dict, description="资源分布")
    technology_level: str = Field(..., description="技术水平")
    social_structure: Dict[str, str] = Field(default_factory=dict, description="社会结构")
    constraints: List[WorldConstraint] = Field(default_factory=list, description="世界约束")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
