from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import uuid
from datetime import datetime


class BaseAgent(ABC):
    """Agent基类 - 所有子Agent的抽象基类"""

    def __init__(self, agent_id: Optional[str] = None):
        self.agent_id = agent_id or f"agent_{uuid.uuid4().hex[:8]}"
        self.created_at = datetime.utcnow()

    @abstractmethod
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        处理输入数据并返回结果

        Args:
            input_data: 输入数据字典

        Returns:
            处理结果字典
        """
        pass

    def generate_id(self, prefix: str = "item") -> str:
        """生成唯一ID"""
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def get_timestamp(self) -> str:
        """获取当前时间戳"""
        return datetime.utcnow().isoformat()
