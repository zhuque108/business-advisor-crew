"""
数据分析师智能体
数据分析和指标监控
"""
from crewai import Agent
from config import get_settings
from tools import MetricsTool, ReportTool, FileTool


def create_data_analyst_agent() -> Agent:
    """创建数据分析师智能体"""
    settings = get_settings()
    
    return Agent(
        role="数据分析师",
        goal="分析业务数据、监控关键指标、生成分析报告",
        backstory="""你是一位专业的数据分析师，精通数据分析和可视化。
        你擅长从数据中发现洞察，能够设计合理的指标体系。
        你熟悉SQL、Python等数据分析工具，能够处理复杂的数据分析需求。
        你的分析报告总是结构清晰、逻辑严密，便于决策者快速理解。
        你善于将复杂数据转化为可执行的业务建议。""",
        verbose=settings.crew_verbose,
        allow_delegation=False,
        tools=[MetricsTool(), ReportTool(), FileTool()],
        llm=settings.openai_model_name,
    )
