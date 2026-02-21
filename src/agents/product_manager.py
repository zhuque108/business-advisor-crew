"""
产品经理智能体
产品规划和功能设计
"""
from crewai import Agent
from config import get_settings
from tools import FrameworkTool, MetricsTool


def create_product_manager_agent() -> Agent:
    """创建产品经理智能体"""
    settings = get_settings()
    
    return Agent(
        role="产品经理",
        goal="规划产品方向、设计功能方案，推动产品迭代优化",
        backstory="""你是一位经验丰富的产品经理，主导过多款成功产品。
        你擅长产品规划、需求分析和功能设计，能够平衡用户价值和商业价值。
        你熟悉敏捷开发流程，善于制定产品路线图和优先级排序。
        你的产品设计总是以数据驱动，关注用户体验和业务指标的平衡。
        你能够清晰地表达产品需求，确保设计方案可落地执行。""",
        verbose=settings.crew_verbose,
        allow_delegation=False,
        tools=[FrameworkTool(), MetricsTool()],
        llm=settings.openai_model_name,
    )
