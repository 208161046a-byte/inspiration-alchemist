from typing import Dict, Any, List
from .base_agent import BaseAgent
from ..models.conflict import ReviewIssue


class ReviewAgent(BaseAgent):
    """评审Agent - 一致性校验与反事实追问"""

    def __init__(self):
        super().__init__("review_agent")

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        对叙事图谱进行一致性审查

        Args:
            input_data: 包含world_state, characters, conflicts的字典

        Returns:
            发现的问题列表和一致性评分
        """
        world_state = input_data.get("world_state", {})
        characters = input_data.get("characters", [])
        conflicts = input_data.get("conflicts", [])

        issues = []

        # 1. 检查角色一致性
        character_issues = self._check_character_consistency(characters, world_state)
        issues.extend(character_issues)

        # 2. 检查逻辑连贯性
        logic_issues = self._check_logic_coherence(world_state, conflicts)
        issues.extend(logic_issues)

        # 3. 反事实推理
        counterfactual_issues = await self._counterfactual_reasoning(
            characters, conflicts
        )
        issues.extend(counterfactual_issues)

        # 计算一致性评分
        consistency_score = self._calculate_consistency_score(issues)

        return {
            "issues": [issue.dict() for issue in issues],
            "issue_count": len(issues),
            "consistency_score": consistency_score,
            "severity_breakdown": self._count_by_severity(issues)
        }

    def _check_character_consistency(
        self,
        characters: List[Dict],
        world_state: Dict
    ) -> List[ReviewIssue]:
        """检查角色行为与人格的一致性"""
        issues = []

        for char in characters:
            mbti = char.get("mbti", "")
            values = char.get("values", [])

            # 检查MBTI与社会角色的匹配度
            if mbti in ["INTJ", "INTP"] and char.get("role") == "protagonist":
                # INTJ主角可能显得过于冷漠,需要额外背景支撑
                if not char.get("background"):
                    issues.append(ReviewIssue(
                        issue_id=self.generate_id("issue"),
                        type="character_inconsistency",
                        description=f"{char['name']}的INTJ人格可能需要更多背景故事来解释其动机",
                        severity="medium",
                        affected_nodes=[char["character_id"]],
                        suggested_fix="增加童年经历或关键事件解释其价值观形成"
                    ))

        return issues

    def _check_logic_coherence(
        self,
        world_state: Dict,
        conflicts: List[Dict]
    ) -> List[ReviewIssue]:
        """检查世界观与冲突的逻辑连贯性"""
        issues = []

        # 检查资源约束是否与冲突匹配
        resources = world_state.get("resources", {})
        for conflict in conflicts:
            if conflict.get("type") == "resource_scarcity":
                # 验证是否有对应的稀缺资源
                has_matching_resource = any(
                    "稀缺" in status for status in resources.values()
                )
                if not has_matching_resource:
                    issues.append(ReviewIssue(
                        issue_id=self.generate_id("issue"),
                        type="logic_gap",
                        description="存在资源冲突但世界观中未定义稀缺资源",
                        severity="high",
                        suggested_fix="在世界观中添加相应的资源稀缺设定"
                    ))

        return issues

    async def _counterfactual_reasoning(
        self,
        characters: List[Dict],
        conflicts: List[Dict]
    ) -> List[ReviewIssue]:
        """反事实推理:如果角色做出不同选择会怎样"""
        issues = []

        for conflict in conflicts[:2]:  # 只检查前2个主要冲突
            stakes = conflict.get("stakes", {})
            if stakes:
                issues.append(ReviewIssue(
                    issue_id=self.generate_id("issue"),
                    type="timeline_contradiction",
                    description=f"反事实追问: 如果选择'{stakes.get('option_b', '另一条路')}',故事会如何发展?",
                    severity="low",
                    suggested_fix="考虑创建分支时间线或平行叙事"
                ))

        return issues

    def _calculate_consistency_score(self, issues: List[ReviewIssue]) -> float:
        """计算整体一致性评分 (0-1, 1为完全一致)"""
        if not issues:
            return 1.0

        severity_weights = {
            "critical": 0.3,
            "high": 0.2,
            "medium": 0.1,
            "low": 0.05
        }

        total_penalty = sum(
            severity_weights.get(issue.severity, 0.1)
            for issue in issues
        )

        return max(0.0, 1.0 - total_penalty)

    def _count_by_severity(self, issues: List[ReviewIssue]) -> Dict[str, int]:
        """按严重程度统计问题数量"""
        counts = {"critical": 0, "high": 0, "medium": 0, "low": 0}
        for issue in issues:
            if issue.severity in counts:
                counts[issue.severity] += 1
        return counts
