"""
产品规划任务
"""
from crewai import Task
from typing import Optional


def create_product_task(description: str, agent) -> Task:
    """创建产品规划任务"""
    return Task(
        description=f"""
        分析以下产品问题:
        
        {description}
        
        请从以下维度进行分析:
        1. 用户需求 - 分析目标用户的核心需求
        2. 功能规划 - 提出功能设计方案
        3. 优先级排序 - 基于价值和成本进行优先级排序
        4. 差异化定位 - 分析产品如何与竞品区分
        5. 路线图建议 - 提供产品迭代路线图建议
        6. 成功指标 - 定义衡量产品成功的核心指标
        
        使用商业模式画布等框架辅助分析。
        """,
        expected_output="一份产品规划报告，包含需求分析、功能设计、优先级排序和路线图",
        agent=agent,
    )
