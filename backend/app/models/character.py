from pydantic import BaseModel, Field
from typing import Dict, List, Optional
from datetime import datetime


class BigFivePersonality(BaseModel):
    """大五人格模型"""
    openness: float = Field(..., ge=0, le=1, description="开放性")
    conscientiousness: float = Field(..., ge=0, le=1, description="尽责性")
    extraversion: float = Field(..., ge=0, le=1, description="外向性")
    agreeableness: float = Field(..., ge=0, le=1, description="宜人性")
    neuroticism: float = Field(..., ge=0, le=1, description="神经质")


class CharacterProfile(BaseModel):
    """角色档案"""
    character_id: str = Field(..., description="角色ID")
    name: str = Field(..., description="角色姓名")
    role: str = Field(..., description="角色定位: protagonist/antagonist/supporting")
    mbti: str = Field(..., description="MBTI人格类型")
    big_five: BigFivePersonality = Field(..., description="大五人格")
    background: str = Field(..., description="背景故事")
    core_motivation: str = Field(..., description="核心动机")
    stress_response: str = Field(..., description="压力反应模式")
    values: List[str] = Field(default_factory=list, description="核心价值观")
    relationships: Dict[str, str] = Field(default_factory=dict, description="与其他角色的关系")
    created_at: datetime = Field(default_factory=datetime.utcnow)


class CharacterDecision(BaseModel):
    """角色决策记录"""
    decision_id: str = Field(..., description="决策ID")
    character_id: str = Field(..., description="角色ID")
    situation: str = Field(..., description="情境描述")
    decision: str = Field(..., description="做出的决策")
    reasoning: str = Field(..., description="推理过程")
    personality_influence: Dict[str, float] = Field(
        default_factory=dict,
        description="人格特质对决策的影响权重"
    )
    timestamp: datetime = Field(default_factory=datetime.utcnow)
