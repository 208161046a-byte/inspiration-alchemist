from typing import Dict, Any, List
import asyncio
from .base_agent import BaseAgent
from .world_agent import WorldAgent
from .character_agent import CharacterAgent
from .conflict_agent import ConflictAgent
from .review_agent import ReviewAgent
from ..models.narrative_graph import NarrativeGraph, NarrativeNode, Edge


class MasterAgent(BaseAgent):
    """主控Agent - 协调各子Agent工作,生成完整叙事图谱"""

    def __init__(self):
        super().__init__("master_agent")
        self.world_agent = WorldAgent()
        self.character_agent = CharacterAgent()
        self.conflict_agent = ConflictAgent()
        self.review_agent = ReviewAgent()

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        处理核心意象,启动完整的创意孵化流程

        Args:
            input_data: 包含core_concept的字典

        Returns:
            完整的叙事图谱
        """
        core_concept = input_data.get("core_concept", "")

        print(f"[Master Agent] 开始处理核心意象: {core_concept}")

        # Step 1: 世界观生成
        print("[Master Agent] Step 1: 生成世界观...")
        world_result = await self.world_agent.process({
            "core_concept": core_concept
        })
        world_state = world_result["world_state"]

        # Step 2: 角色生成
        print("[Master Agent] Step 2: 生成角色...")
        character_result = await self.character_agent.process({
            "core_concept": core_concept,
            "world_state": world_state
        })
        characters = character_result["characters"]

        # Step 3: 冲突生成
        print("[Master Agent] Step 3: 生成冲突...")
        conflict_result = await self.conflict_agent.process({
            "world_state": world_state,
            "characters": characters
        })
        conflicts = conflict_result["conflicts"]

        # Step 4: 一致性审查
        print("[Master Agent] Step 4: 一致性审查...")
        review_result = await self.review_agent.process({
            "world_state": world_state,
            "characters": characters,
            "conflicts": conflicts
        })

        # Step 5: 构建叙事图谱
        print("[Master Agent] Step 5: 构建叙事图谱...")
        graph = await self._build_narrative_graph(
            core_concept, world_state, characters, conflicts, review_result
        )

        print(f"[Master Agent] 完成! 生成图谱ID: {graph.graph_id}")

        return {
            "graph": graph.dict(),
            "world_state": world_state,
            "characters": characters,
            "conflicts": conflicts,
            "review": review_result,
            "status": "completed"
        }

    async def _build_narrative_graph(
        self,
        core_concept: str,
        world_state: Dict,
        characters: List[Dict],
        conflicts: List[Dict],
        review_result: Dict
    ) -> NarrativeGraph:
        """构建叙事图谱"""
        graph_id = self.generate_id("graph")
        nodes = []
        edges = []

        # 添加世界观节点
        world_node = NarrativeNode(
            id=self.generate_id("node"),
            type="world_state",
            title=f"世界: {core_concept}",
            content=world_state,
            metadata={"consistency_score": review_result["consistency_score"]}
        )
        nodes.append(world_node)

        # 添加角色节点
        character_ids = []
        for char in characters:
            char_node = NarrativeNode(
                id=self.generate_id("node"),
                type="character",
                title=char["name"],
                content=char,
                metadata={"role": char["role"]}
            )
            nodes.append(char_node)
            character_ids.append(char["character_id"])

            # 连接到世界观
            edges.append(Edge(
                source=world_node.id,
                target=char_node.id,
                relationship="influences",
                weight=0.8,
                description="世界观塑造角色"
            ))

        # 添加冲突节点
        conflict_ids = []
        for conflict in conflicts:
            conf_node = NarrativeNode(
                id=self.generate_id("node"),
                type="conflict",
                title=conflict["description"][:50] + "...",
                content=conflict,
                metadata={"intensity": conflict["intensity"]}
            )
            nodes.append(conf_node)
            conflict_ids.append(conflict["conflict_id"])

            # 连接到相关角色
            involved = conflict.get("involved_characters", [])
            for char_id in involved:
                # 找到对应角色的节点
                for node in nodes:
                    if node.type == "character" and node.content.get("character_id") == char_id:
                        edges.append(Edge(
                            source=conf_node.id,
                            target=node.id,
                            relationship="influences",
                            weight=conflict["intensity"] / 10.0,
                            description="冲突影响角色"
                        ))

        # 构建图谱
        graph = NarrativeGraph(
            graph_id=graph_id,
            core_concept=core_concept,
            nodes=nodes,
            edges=edges,
            characters=character_ids,
            conflicts=conflict_ids,
            consistency_score=review_result["consistency_score"],
            status="completed"
        )

        return graph
