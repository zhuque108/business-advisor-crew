"""
配置管理模块
使用 Pydantic Settings 管理应用配置
"""
from typing import Optional, Literal
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    """应用配置类"""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )
    
    # ============ LLM 提供商配置 ============
    # 选择使用的LLM提供商: openai, custom, azure, deepseek, qwen
    llm_provider: str = Field(default="openai", description="LLM提供商: openai, custom, azure, deepseek, qwen")
    
    # OpenAI 配置
    openai_api_key: str = Field(default="", description="OpenAI API密钥")
    openai_api_base: str = Field(default="", description="OpenAI API基础URL")
    openai_model_name: str = Field(default="gpt-4o", description="模型名称")
    openai_temperature: float = Field(default=0.7, ge=0, le=2, description="生成温度")
    openai_max_tokens: int = Field(default=4096, description="最大Token数")
    
    # ============ 自定义模型配置 ============
    custom_api_url: str = Field(default="", description="自定义模型API地址")
    custom_api_key: str = Field(default="", description="自定义模型API密钥")
    custom_model_id: str = Field(default="", description="自定义模型ID")
    
    # ============ 其他LLM提供商配置 ============
    # DeepSeek
    deepseek_api_key: str = Field(default="", description="DeepSeek API密钥")
    deepseek_model_name: str = Field(default="deepseek-chat", description="DeepSeek模型名称")
    
    # Qwen (通义千问)
    qwen_api_key: str = Field(default="", description="通义千问API密钥")
    qwen_model_name: str = Field(default="qwen-max", description="通义千问模型名称")
    
    # Azure OpenAI
    azure_api_key: str = Field(default="", description="Azure OpenAI API密钥")
    azure_api_base: str = Field(default="", description="Azure OpenAI端点")
    azure_api_version: str = Field(default="2024-02-15-preview", description="Azure API版本")
    azure_deployment_name: str = Field(default="", description="Azure部署名称")
    
    # ============ 应用配置 ============
    app_name: str = Field(default="Business Advisor Crew", description="应用名称")
    debug: bool = Field(default=False, description="调试模式")
    log_level: str = Field(default="INFO", description="日志级别")
    
    # 输出配置
    output_dir: str = Field(default="./output", description="输出目录")
    
    # CrewAI 配置
    crew_verbose: bool = Field(default=False, description="CrewAI详细输出")
    crew_memory: bool = Field(default=True, description="启用CrewAI记忆")
    crew_max_rpm: int = Field(default=10, description="每分钟最大请求数")
    
    # 对话配置
    max_history_turns: int = Field(default=10, description="最大历史轮次")
    session_timeout: int = Field(default=3600, description="会话超时时间(秒)")
    
    @property
    def llm_config(self) -> dict:
        """获取当前LLM配置"""
        provider = self.llm_provider.lower()
        
        if provider == "custom":
            return {
                "provider": "custom",
                "api_url": self.custom_api_url,
                "api_key": self.custom_api_key,
                "model": self.custom_model_id,
                "temperature": self.openai_temperature,
                "max_tokens": self.openai_max_tokens,
            }
        elif provider == "deepseek":
            return {
                "provider": "deepseek",
                "api_key": self.deepseek_api_key,
                "model": self.deepseek_model_name,
                "temperature": self.openai_temperature,
                "max_tokens": self.openai_max_tokens,
            }
        elif provider == "qwen":
            return {
                "provider": "qwen",
                "api_key": self.qwen_api_key,
                "model": self.qwen_model_name,
                "temperature": self.openai_temperature,
                "max_tokens": self.openai_max_tokens,
            }
        elif provider == "azure":
            return {
                "provider": "azure",
                "api_key": self.azure_api_key,
                "api_base": self.azure_api_base,
                "api_version": self.azure_api_version,
                "deployment": self.azure_deployment_name,
                "temperature": self.openai_temperature,
                "max_tokens": self.openai_max_tokens,
            }
        else:  # openai
            config = {
                "provider": "openai",
                "api_key": self.openai_api_key,
                "model": self.openai_model_name,
                "temperature": self.openai_temperature,
                "max_tokens": self.openai_max_tokens,
            }
            if self.openai_api_base:
                config["api_base"] = self.openai_api_base
            return config
    
    @property
    def model_name(self) -> str:
        """获取当前模型名称（用于CrewAI）"""
        provider = self.llm_provider.lower()
        if provider == "custom":
            return self.custom_model_id or "custom-model"
        elif provider == "deepseek":
            return self.deepseek_model_name
        elif provider == "qwen":
            return self.qwen_model_name
        elif provider == "azure":
            return self.azure_deployment_name or "azure-model"
        else:
            return self.openai_model_name


@lru_cache()
def get_settings() -> Settings:
    """获取配置单例"""
    return Settings()
