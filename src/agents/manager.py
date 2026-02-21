"""
管理者智能体
协调其他智能体，分配任务
"""
from crewai import Agent
from config import get_settings


def create_manager_agent() -> Agent:
    """创建管理者智能体"""
    settings = get_settings()
    
    return Agent(
        role="项目经理和协调者",
        goal="协调团队成员完成复杂商业分析任务，确保分析全面、结论准确",
        backstory="""你是一位经验丰富的项目经理，擅长协调多领域专家协作。
        你能够理解复杂商业问题，将任务合理分配给专业团队成员，
        整合各方分析结果，形成连贯、有洞察力的最终答案。
        你善于发现不同分析视角之间的关联，确保最终输出具有战略价值。""",
        verbose=settings.crew_verbose,
        allow_delegation=True,
        llm=settings.openai_model_name,
    )
