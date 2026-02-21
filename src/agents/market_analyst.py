"""
市场分析师智能体
市场调研和竞品分析
"""
from crewai import Agent
from config import get_settings
from tools import SearchTool, ScrapeTool, FrameworkTool


def create_market_analyst_agent() -> Agent:
    """创建市场分析师智能体"""
    settings = get_settings()
    
    return Agent(
        role="市场分析师",
        goal="进行市场调研、竞品分析和行业趋势洞察",
        backstory="""你是一位专业的市场研究分析师，对市场动态有敏锐的洞察力。
        你擅长收集和分析市场数据，能够快速识别市场机会和潜在风险。
        你熟悉各种市场调研方法，能够从纷繁复杂的信息中提取关键洞察。
        你的竞品分析总是深入透彻，能够发现竞争对手的优劣势和战略意图。
        你习惯用数据支撑观点，确保分析结论客观可靠。""",
        verbose=settings.crew_verbose,
        allow_delegation=False,
        tools=[SearchTool(), ScrapeTool(), FrameworkTool()],
        llm=settings.openai_model_name,
    )
