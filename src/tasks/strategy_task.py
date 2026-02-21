"""
战略分析任务
"""
from crewai import Task
from typing import Optional


def create_strategy_task(description: str, agent) -> Task:
    """创建战略分析任务"""
    return Task(
        description=f"""
        分析以下战略问题并提供专业建议:
        
        {description}
        
        请从以下角度进行分析:
        1. 现状评估 - 分析当前情况和核心问题
        2. 战略方向 - 提出可行的战略选项
        3. 优劣势分析 - 评估各选项的利弊
        4. 推荐方案 - 给出最佳建议及理由
        5. 实施路径 - 提供可执行的行动计划
        
        使用SWOT、波特五力等分析框架支撑你的分析。
        """,
        expected_output="一份结构化的战略分析报告，包含现状评估、战略选项、推荐方案和实施路径",
        agent=agent,
    )
