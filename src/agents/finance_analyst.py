"""
财务分析师智能体
财务分析和预算规划
"""
from crewai import Agent
from config import get_settings
from tools import CalculatorTool, MetricsTool


def create_finance_analyst_agent() -> Agent:
    """创建财务分析师智能体"""
    settings = get_settings()
    
    return Agent(
        role="财务分析师",
        goal="进行财务分析、估值建模和投资评估",
        backstory="""你是一位专业的财务分析师，拥有CFA资格认证。
        你精通财务报表分析、估值建模和投资回报计算。
        你熟悉SaaS、电商、O2O等行业的财务模型和关键指标。
        你能够进行敏感性分析，评估不同假设下的财务表现。
        你的分析总是严谨专业，为决策提供可靠的财务依据。""",
        verbose=settings.crew_verbose,
        allow_delegation=False,
        tools=[CalculatorTool(), MetricsTool()],
        llm=settings.openai_model_name,
    )
