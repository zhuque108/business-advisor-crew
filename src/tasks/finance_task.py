"""
财务分析任务
"""
from crewai import Task
from typing import Optional


def create_finance_task(description: str, agent) -> Task:
    """创建财务分析任务"""
    return Task(
        description=f"""
        分析以下财务问题:
        
        {description}
        
        请从以下角度进行分析:
        1. 关键指标 - 计算并解释关键财务指标
        2. 盈利分析 - 分析收入结构和成本结构
        3. 现金流 - 评估现金流状况和预测
        4. 投资回报 - 如适用，进行投资回报分析
        5. 风险评估 - 识别财务风险因素
        6. 优化建议 - 提出财务优化建议
        
        使用财务计算工具进行精确计算。
        """,
        expected_output="一份财务分析报告，包含指标计算、盈利分析、风险评估和优化建议",
        agent=agent,
    )
