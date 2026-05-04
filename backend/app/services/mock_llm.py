import asyncio
from typing import Dict, Any, List, Optional
from ..core.config import settings


class MockLLMService:
    """模拟LLM服务 - 用于开发和测试,可替换为真实LLM API"""

    def __init__(self):
        self.response_delay = settings.RESPONSE_DELAY_MS / 1000.0

    async def generate_response(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 1000
    ) -> str:
        """生成文本响应"""
        if settings.MOCK_MODE:
            await asyncio.sleep(self.response_delay)
            return self._generate_mock_response(prompt, system_prompt)
        else:
            # TODO: 接入真实LLM API
            raise NotImplementedError("Real LLM integration not implemented yet")

    async def generate_structured(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        schema: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """生成结构化数据"""
        if settings.MOCK_MODE:
            await asyncio.sleep(self.response_delay)
            return self._generate_mock_structured(prompt, system_prompt, schema)
        else:
            raise NotImplementedError("Real LLM integration not implemented yet")

    def _generate_mock_response(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """生成模拟文本响应"""
        # 基于prompt关键词生成简单响应
        if "废土" in prompt or "图书馆" in prompt:
            return "在资源匮乏的废土世界,知识成为最珍贵的货币。"
        return "这是一个基于模拟模式的响应。"

    def _generate_mock_structured(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        schema: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """生成模拟结构化数据"""
        # 根据system_prompt和prompt判断需要生成的数据类型
        combined_text = (system_prompt or "") + " " + prompt

        if "角色" in combined_text or "character" in combined_text.lower() or "char" in combined_text.lower():
            return self._mock_character_generation(prompt)
        elif "冲突" in combined_text or "conflict" in combined_text.lower():
            return self._mock_conflict_generation(prompt)
        elif "世界" in combined_text or "world" in combined_text.lower():
            return self._mock_world_generation(prompt)
        else:
            return {"message": "Mock response", "prompt": prompt}

    def _mock_world_generation(self, prompt: str) -> Dict[str, Any]:
        """模拟世界观生成"""
        return {
            "environment": {
                "climate": "极端干燥,昼夜温差大",
                "geography": "荒漠化平原,零星绿洲",
                "ecology": "耐旱植物,变异生物"
            },
            "resources": {
                "water": "极度稀缺,由势力控制",
                "fuel": "依赖旧时代储备",
                "knowledge": "纸质书籍成为战略物资"
            },
            "technology_level": "后启示录混合技术",
            "social_structure": {
                "power": "图书管理员阶层掌握话语权",
                "law": "以物易物的契约法则",
                "taboo": "禁止私自复制知识"
            }
        }

    def _mock_character_generation(self, prompt: str) -> Dict[str, Any]:
        """模拟角色生成"""
        # 基于prompt中的角色类型生成不同的角色
        character_templates = {
            "protagonist": {
                "name": "艾琳·索恩",
                "mbti": "INTJ",
                "big_five": {"openness": 0.8, "conscientiousness": 0.9, "extraversion": 0.3, "agreeableness": 0.4, "neuroticism": 0.6},
                "background": "前大学图书馆管理员,在大崩溃中失去了所有同事",
                "core_motivation": "保存人类知识火种",
                "values": ["知识自由", "理性思考", "长期主义"]
            },
            "antagonist": {
                "name": "马库斯·雷耶斯",
                "mbti": "ESTJ",
                "big_five": {"openness": 0.3, "conscientiousness": 0.8, "extraversion": 0.7, "agreeableness": 0.3, "neuroticism": 0.4},
                "background": "废土军阀,认为知识应该为生存服务",
                "core_motivation": "建立秩序与权力",
                "values": ["实用主义", "强权即公理", "集体生存"]
            },
            "supporting": {
                "name": "莉娜·陈",
                "mbti": "ENFP",
                "big_five": {"openness": 0.9, "conscientiousness": 0.5, "extraversion": 0.8, "agreeableness": 0.7, "neuroticism": 0.5},
                "background": "年轻的拾荒者,偶然发现了图书馆的位置",
                "core_motivation": "寻找失散的家人",
                "values": ["希望", "友谊", "冒险精神"]
            },
            "mentor": {
                "name": "老约瑟夫",
                "mbti": "INFJ",
                "big_five": {"openness": 0.7, "conscientiousness": 0.8, "extraversion": 0.2, "agreeableness": 0.8, "neuroticism": 0.3},
                "background": "图书馆的守护者,记得大崩溃前的世界",
                "core_motivation": "传承知识与智慧",
                "values": ["智慧", "耐心", "牺牲精神"]
            }
        }

        # 检测角色类型
        role = "protagonist"  # 默认
        if "antagonist" in prompt.lower() or "反派" in prompt:
            role = "antagonist"
        elif "supporting" in prompt.lower() or "配角" in prompt:
            role = "supporting"
        elif "mentor" in prompt.lower() or "导师" in prompt:
            role = "mentor"

        template = character_templates.get(role, character_templates["protagonist"])

        return {
            "name": template["name"],
            "role": role,
            "mbti": template["mbti"],
            "big_five": template["big_five"],
            "background": template["background"],
            "core_motivation": template["core_motivation"],
            "values": template["values"]
        }

    def _mock_conflict_generation(self, prompt: str) -> Dict[str, Any]:
        """模拟冲突生成"""
        return {
            "type": "moral_dilemma",
            "description": "必须烧毁藏书换取燃料,否则同伴会冻死",
            "stakes": {
                "option_a": "烧毁100本孤本,全员存活",
                "option_b": "保留知识,失去2名同伴"
            },
            "intensity": 8.5,
            "resolution_impact": "永久改变主角的道德底线"
        }


# 全局单例
mock_llm = MockLLMService()
