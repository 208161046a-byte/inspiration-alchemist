from typing import Dict, Any, List
from .base_agent import BaseAgent
from ..services.mock_llm import mock_llm
from ..models.conflict import ConflictNode, ConflictStakes


class ConflictAgent(BaseAgent):
    """矛盾Agent - 主动注入不可调和的两难困境"""

    CONFLICT_TEMPLATES = [
        {
            "type": "moral_dilemma",
            "pattern": "必须牺牲{resource_a}才能保全{resource_b}",
            "intensity_range": (7, 10)
        },
        {
            "type": "resource_scarcity",
            "pattern": "{group_a}与{group_b}争夺有限的{resource}",
            "intensity_range": (5, 8)
        },
        {
            "type": "ideological",
            "pattern": "{belief_a}与{belief_b}的根本对立",
            "intensity_range": (6, 9)
        },
        {
            "type": "interpersonal",
            "pattern": "{character_a}的信任被{character_b}背叛",
            "intensity_range": (4, 7)
        }
    ]

    def __init__(self):
        super().__init__("conflict_agent")

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        基于世界观和角色生成冲突

        Args:
            input_data: 包含world_state和characters的字典

        Returns:
            生成的冲突列表
        """
        world_state = input_data.get("world_state", {})
        characters = input_data.get("characters", [])

        conflicts = []

        # 生成主要冲突(基于世界观)
        main_conflicts = await self._generate_world_conflicts(world_state)
        conflicts.extend(main_conflicts)

        # 生成角色间冲突
        if len(characters) >= 2:
            character_conflicts = await self._generate_character_conflicts(
                characters, world_state
            )
            conflicts.extend(character_conflicts)

        return {
            "conflicts": conflicts,
            "conflict_count": len(conflicts)
        }

    async def _generate_world_conflicts(self, world_state: Dict) -> List[Dict]:
        """基于世界观生成冲突"""
        conflicts = []

        # 从资源稀缺性生成冲突
        resources = world_state.get("resources", {})
        scarce_resources = [
            res for res, status in resources.items()
            if "稀缺" in status or "极度" in status
        ]

        for resource in scarce_resources[:2]:  # 最多2个资源冲突
            conflict_data = await mock_llm.generate_structured(
                prompt=f"围绕'{resource}'资源稀缺生成一个两难困境",
                system_prompt="conflict generation"
            )

            stakes = ConflictStakes(
                option_a=conflict_data.get("stakes", {}).get("option_a", "选项A"),
                option_b=conflict_data.get("stakes", {}).get("option_b", "选项B")
            )

            conflict = ConflictNode(
                conflict_id=self.generate_id("conf"),
                type=conflict_data.get("type", "resource_scarcity"),
                description=conflict_data.get("description", ""),
                stakes=stakes,
                intensity=conflict_data.get("intensity", 7.0),
                resolution_impact=conflict_data.get("resolution_impact", "")
            )
            conflicts.append(conflict.dict())

        return conflicts

    async def _generate_character_conflicts(
        self,
        characters: List[Dict],
        world_state: Dict
    ) -> List[Dict]:
        """生成角色间冲突"""
        conflicts = []

        # 价值观冲突
        for i in range(len(characters) - 1):
            for j in range(i + 1, len(characters)):
                char_a = characters[i]
                char_b = characters[j]

                # 检查价值观是否冲突
                values_a = set(char_a.get("values", []))
                values_b = set(char_b.get("values", []))

                if values_a and values_b:
                    conflicting_values = values_a.symmetric_difference(values_b)
                    if conflicting_values:
                        conflict = ConflictNode(
                            conflict_id=self.generate_id("conf"),
                            type="ideological",
                            description=f"{char_a['name']}的{list(conflicting_values)[0]}与{char_b['name']}的价值观冲突",
                            stakes=ConflictStakes(
                                option_a=f"坚持{char_a['name']}的立场",
                                option_b=f"妥协以维持关系"
                            ),
                            intensity=6.5,
                            involved_characters=[char_a["character_id"], char_b["character_id"]],
                            resolution_impact="影响角色关系走向"
                        )
                        conflicts.append(conflict.dict())

        return conflicts[:3]  # 最多3个角色冲突

    def calculate_tension_score(self, conflicts: List[Dict]) -> float:
        """计算整体情节张力评分"""
        if not conflicts:
            return 0.0

        intensities = [c.get("intensity", 0) for c in conflicts]
        avg_intensity = sum(intensities) / len(intensities)
        max_intensity = max(intensities)

        # 综合评分: 平均强度占60%,最高强度占40%
        tension_score = avg_intensity * 0.6 + max_intensity * 0.4

        return min(tension_score, 10.0)
