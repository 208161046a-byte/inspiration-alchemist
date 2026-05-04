from pydantic import BaseModel, Field
from typing import Dict, List, Optional
from datetime import datetime


class ConflictStakes(BaseModel):
    """冲突赌注"""
    option_a: str = Field(..., description="选项A的后果")
    option_b: str = Field(..., description="选项B的后果")


class ConflictNode(BaseModel):
    """冲突节点"""
    conflict_id: str = Field(..., description="冲突ID")
    type: str = Field(..., description="冲突类型: moral_dilemma/resource_scarcity/ideological/interpersonal")
    description: str = Field(..., description="冲突描述")
    stakes: ConflictStakes = Field(..., description="冲突赌注")
    intensity: float = Field(..., ge=0, le=10, description="冲突强度 0-10")
    involved_characters: List[str] = Field(default_factory=list, description="涉及的角色ID列表")
    resolution_impact: str = Field(..., description="解决后的影响")
    resolved: bool = Field(default=False, description="是否已解决")
    resolution: Optional[str] = Field(None, description="解决方式")
    created_at: datetime = Field(default_factory=datetime.utcnow)


class ReviewIssue(BaseModel):
    """评审问题"""
    issue_id: str = Field(..., description="问题ID")
    type: str = Field(..., description="问题类型: character_inconsistency/timeline_contradiction/logic_gap")
    description: str = Field(..., description="问题描述")
    severity: str = Field(..., description="严重程度: low/medium/high/critical")
    affected_nodes: List[str] = Field(default_factory=list, description="受影响的节点ID")
    suggested_fix: str = Field(..., description="建议修复方案")
    status: str = Field(default="open", description="状态: open/resolved/ignored")
    created_at: datetime = Field(default_factory=datetime.utcnow)
