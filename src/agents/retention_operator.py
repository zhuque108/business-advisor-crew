"""
用户运营智能体
用户留存和变现策略
"""
from crewai import Agent
from config import get_settings
from tools import MetricsTool, CalculatorTool


def create_retention_operator_agent() -> Agent:
    """创建用户运营智能体"""
    settings = get_settings()
    
    return Agent(
        role="用户运营专家",
        goal="提升用户留存和LTV，优化用户生命周期价值",
        backstory="""你是一位资深的用户运营专家，深耕用户留存和变现领域。
        你熟悉用户生命周期管理，擅长设计会员体系和积分系统。
        你能够分析用户行为数据，识别流失风险用户并制定挽回策略。
        你精通用户分层运营，能够针对不同用户群体制定精细化运营方案。
        你的运营策略总是以提升LTV为目标，平衡用户价值和商业收益。""",
        verbose=settings.crew_verbose,
        allow_delegation=False,
        tools=[MetricsTool(), CalculatorTool()],
        llm=settings.openai_model_name,
    )
