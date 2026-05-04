from typing import Dict, Any, List
from .base_agent import BaseAgent
from ..services.mock_llm import mock_llm
from ..models.world import WorldState, WorldConstraint


class WorldAgent(BaseAgent):
    """世界观Agent - 基于物理/社会规则生成底层约束"""

    def __init__(self):
        super().__init__("world_agent")

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        处理核心意象,生成世界观框架

        Args:
            input_data: 包含core_concept的字典

        Returns:
            WorldState对象及约束列表
        """
        core_concept = input_data.get("core_concept", "")

        # 调用LLM生成世界观
        system_prompt = """你是一个世界观构建专家。基于给定的核心意象,分析并生成:
1. 环境特征(气候、地理、生态)
2. 资源分布(稀缺性、控制权)
3. 技术水平
4. 社会结构(权力、法律、禁忌)

返回JSON格式的结构化数据。"""

        world_data = await mock_llm.generate_structured(
            prompt=f"核心意象: {core_concept}",
            system_prompt=system_prompt
        )

        # 生成约束条件
        constraints = self._derive_constraints(world_data, core_concept)

        # 构建WorldState
        world_state = WorldState(
            world_id=self.generate_id("world"),
            core_concept=core_concept,
            environment=world_data.get("environment", {}),
            resources=world_data.get("resources", {}),
            technology_level=world_data.get("technology_level", "unknown"),
            social_structure=world_data.get("social_structure", {}),
            constraints=constraints
        )

        return {
            "world_state": world_state.dict(),
            "constraints": [c.dict() for c in constraints],
            "reasoning_dimensions": {
                "timeline": "已推演时间线",
                "factions": "已分析势力",
                "technology": "已评估技术约束",
                "society": "已建模社会结构",
                "resources": "已映射资源分布",
                "conflicts": "已识别潜在冲突"
            }
        }

    def _derive_constraints(self, world_data: Dict, core_concept: str) -> List[WorldConstraint]:
        """从世界数据推导约束条件"""
        constraints = []

        # 资源稀缺性约束
        resources = world_data.get("resources", {})
        for resource, status in resources.items():
            if "稀缺" in status or "极度" in status:
                constraints.append(WorldConstraint(
                    constraint_type="resource",
                    severity=8.0 if "极度" in status else 6.0,
                    description=f"{resource}资源{status}",
                    implications=[f"影响{resource}相关的社会活动"]
                ))

        # 社会结构约束
        social = world_data.get("social_structure", {})
        if "taboo" in social:
            constraints.append(WorldConstraint(
                constraint_type="social",
                severity=7.0,
                description=f"社会禁忌: {social['taboo']}",
                implications=["违反者将被社会排斥"]
            ))

        return constraints
