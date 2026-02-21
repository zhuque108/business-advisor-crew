"""
增长策略任务
"""
from crewai import Task
from typing import Optional


def create_growth_task(description: str, agent) -> Task:
    """创建增长策略任务"""
    return Task(
        description=f"""
        分析以下增长问题:
        
        {description}
        
        请完成以下分析:
        1. 现状诊断 - 分析当前增长瓶颈和机会
        2. 增长模型 - 基于AARRR模型分析各环节
        3. 策略建议 - 针对关键环节提出增长策略
        4. 实验设计 - 设计增长实验验证假设
        5. 指标体系 - 建立增长指标监控体系
        6. 预期效果 - 估算策略实施后的预期效果
        
        使用指标计算工具进行量化分析。
        """,
        expected_output="一份增长策略报告，包含现状诊断、策略建议、实验设计和指标体系",
        agent=agent,
    )
