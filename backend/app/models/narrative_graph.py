from pydantic import BaseModel, Field
from typing import Dict, List, Optional, Literal
from datetime import datetime


class Edge(BaseModel):
    """图谱边"""
    source: str = Field(..., description="源节点ID")
    target: str = Field(..., description="目标节点ID")
    relationship: Literal["causes", "prevents", "influences", "contradicts"] = Field(
        ...,
        description="关系类型"
    )
    weight: float = Field(..., ge=0, le=1, description="影响强度 0-1")
    description: Optional[str] = Field(None, description="关系描述")


class NarrativeNode(BaseModel):
    """叙事节点"""
    id: str = Field(..., description="节点ID")
    type: Literal["event", "decision", "character", "world_state", "conflict"] = Field(
        ...,
        description="节点类型"
    )
    title: str = Field(..., description="节点标题")
    content: Dict = Field(default_factory=dict, description="节点内容")
    connections: List[Edge] = Field(default_factory=list, description="连接关系")
    metadata: Dict = Field(default_factory=dict, description="元数据: 时间戳、冲突强度、一致性评分等")
    created_at: datetime = Field(default_factory=datetime.utcnow)


class NarrativeGraph(BaseModel):
    """叙事图谱"""
    graph_id: str = Field(..., description="图谱ID")
    core_concept: str = Field(..., description="核心意象")
    nodes: List[NarrativeNode] = Field(default_factory=list, description="节点列表")
    edges: List[Edge] = Field(default_factory=list, description="边列表")
    characters: List[str] = Field(default_factory=list, description="角色ID列表")
    conflicts: List[str] = Field(default_factory=list, description="冲突ID列表")
    consistency_score: float = Field(default=1.0, ge=0, le=1, description="一致性评分")
    status: str = Field(default="generating", description="状态: generating/completed/reviewing")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
