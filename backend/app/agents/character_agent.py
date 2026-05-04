from typing import Dict, Any, List
from .base_agent import BaseAgent
from ..services.mock_llm import mock_llm
from ..models.character import CharacterProfile, BigFivePersonality


class CharacterAgent(BaseAgent):
    """人物Agent - 依据MBTI与大五人格模型推演角色决策倾向"""

    # MBTI压力反应映射表
    STRESS_RESPONSES = {
        "INTJ": "理性化防御,倾向于控制而非合作",
        "INTP": "过度分析导致瘫痪,逃避情感接触",
        "ENTJ": "变得独裁,忽视他人感受",
        "ENTP": "争论成瘾,挑衅权威",
        "INFJ": "理想主义崩溃,自我隔离",
        "INFP": "情绪爆发,非理性行为",
        "ENFJ": "操控他人,道德绑架",
        "ENFP": "注意力分散,承诺恐惧",
        "ISTJ": "固执己见,拒绝变化",
        "ISFJ": "过度牺牲,怨恨积累",
        "ESTJ": " micromanagement,批评他人",
        "ESFJ": "八卦传播,寻求外部验证",
        "ISTP": "冒险行为,冷漠疏离",
        "ISFP": "感官放纵,逃避现实",
        "ESTP": "冲动决策,剥削他人",
        "ESFP": "寻求刺激,否认问题"
    }

    def __init__(self):
        super().__init__("character_agent")

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        基于世界观和核心意象生成角色

        Args:
            input_data: 包含world_state和core_concept的字典

        Returns:
            生成的角色列表
        """
        core_concept = input_data.get("core_concept", "")
        world_state = input_data.get("world_state", {})

        # 生成3-5个主要角色
        characters = []
        num_characters = 4  # 默认生成4个角色

        for i in range(num_characters):
            character = await self._generate_character(
                core_concept, world_state, i
            )
            characters.append(character)

        return {
            "characters": characters,
            "character_count": len(characters)
        }

    async def _generate_character(
        self,
        core_concept: str,
        world_state: Dict,
        index: int
    ) -> Dict[str, Any]:
        """生成单个角色"""
        roles = ["protagonist", "antagonist", "supporting", "mentor"]
        role = roles[index % len(roles)]

        system_prompt = f"""你是一个角色设计专家。为'{core_concept}'这个设定创建一个{role}角色。
考虑世界观约束:{world_state.get('technology_level', 'unknown')}
返回JSON格式,包含:name, mbti, big_five(五个维度0-1), background, core_motivation, values"""

        char_data = await mock_llm.generate_structured(
            prompt=f"创建第{index + 1}个角色,角色类型: {role}",
            system_prompt=system_prompt
        )

        # 确保有MBTI类型
        mbti = char_data.get("mbti", "INTJ")
        stress_response = self.STRESS_RESPONSES.get(mbti, "未知反应模式")

        # 构建BigFivePersonality
        big_five_data = char_data.get("big_five", {})
        big_five = BigFivePersonality(
            openness=big_five_data.get("openness", 0.5),
            conscientiousness=big_five_data.get("conscientiousness", 0.5),
            extraversion=big_five_data.get("extraversion", 0.5),
            agreeableness=big_five_data.get("agreeableness", 0.5),
            neuroticism=big_five_data.get("neuroticism", 0.5)
        )

        # 构建CharacterProfile
        profile = CharacterProfile(
            character_id=self.generate_id("char"),
            name=char_data.get("name", f"角色_{index + 1}"),
            role=role,
            mbti=mbti,
            big_five=big_five,
            background=char_data.get("background", ""),
            core_motivation=char_data.get("core_motivation", ""),
            stress_response=stress_response,
            values=char_data.get("values", [])
        )

        return profile.dict()

    def predict_decision(
        self,
        character: CharacterProfile,
        situation: str
    ) -> Dict[str, Any]:
        """预测角色在特定情境下的决策"""
        # 基于人格特质计算决策倾向
        decision_weights = {
            "rational": (character.big_five.conscientiousness + (1 - character.big_five.neuroticism)) / 2,
            "emotional": character.big_five.neuroticism,
            "collaborative": character.big_five.agreeableness,
            "independent": (1 - character.big_five.agreeableness + character.big_five.openness) / 2
        }

        # 选择权重最高的决策类型
        dominant_style = max(decision_weights, key=decision_weights.get)

        return {
            "character_id": character.character_id,
            "situation": situation,
            "predicted_decision_style": dominant_style,
            "confidence": decision_weights[dominant_style],
            "weights": decision_weights
        }
