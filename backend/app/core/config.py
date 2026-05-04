from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """应用配置管理"""

    # 服务器配置
    BACKEND_PORT: int = 8000
    FRONTEND_PORT: int = 3000

    # 数据库配置
    DATABASE_URL: str = "sqlite:///./narrative.db"

    # AI模型配置(模拟模式下可选)
    OPENAI_API_KEY: Optional[str] = None
    CLAUDE_API_KEY: Optional[str] = None

    # 日志级别
    LOG_LEVEL: str = "INFO"

    # 模拟LLM配置
    MOCK_MODE: bool = True
    RESPONSE_DELAY_MS: int = 500

    class Config:
        env_file = ".env"


settings = Settings()
