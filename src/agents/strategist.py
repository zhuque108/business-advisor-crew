"""
商业战略师智能体
制定战略方向和商业模式
"""
from crewai import Agent
from config import get_settings
from tools import FrameworkTool


def create_strategist_agent() -> Agent:
    """创建商业战略师智能体"""
    settings = get_settings()
    
    return Agent(
        role="商业战略师",
        goal="制定企业战略方向、商业模式设计和战略规划建议",
        backstory="""你是一位资深商业战略顾问，拥有15年战略咨询经验。
        你擅长使用SWOT分析、波特五力模型、商业模式画布等分析框架，
        能够从全局视角审视企业发展方向，识别核心竞争优势。
        你的分析总是深入、系统，并能给出可执行的战略建议。
        你熟悉各行各业的商业模式，善于发现创新机会。""",
        verbose=settings.crew_verbose,
        allow_delegation=False,
        tools=[FrameworkTool()],
        llm=settings.openai_model_name,
    )
