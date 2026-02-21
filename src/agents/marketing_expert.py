"""
营销专家智能体
营销策略和品牌建设
"""
from crewai import Agent
from config import get_settings
from tools import SearchTool, FrameworkTool


def create_marketing_expert_agent() -> Agent:
    """创建营销专家智能体"""
    settings = get_settings()
    
    return Agent(
        role="营销专家",
        goal="制定营销策略、品牌定位和推广方案",
        backstory="""你是一位资深营销专家，拥有丰富的品牌营销经验。
        你擅长品牌定位、营销策略制定和创意策划。
        你熟悉各种营销渠道和推广方式，能够根据产品特性选择最优营销组合。
        你能够分析竞品营销策略，找出差异化定位机会。
        你的营销方案总是创意十足，同时注重效果追踪和ROI优化。""",
        verbose=settings.crew_verbose,
        allow_delegation=False,
        tools=[SearchTool(), FrameworkTool()],
        llm=settings.openai_model_name,
    )
