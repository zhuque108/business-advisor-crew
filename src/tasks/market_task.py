"""
市场分析任务
"""
from crewai import Task
from typing import Optional


def create_market_task(description: str, agent) -> Task:
    """创建市场分析任务"""
    return Task(
        description=f"""
        分析以下市场问题:
        
        {description}
        
        请完成以下分析:
        1. 市场概况 - 市场规模、增长趋势、发展阶段
        2. 竞争格局 - 主要竞争对手及其市场定位
        3. 用户画像 - 目标用户群体特征和需求
        4. 市场机会 - 识别潜在的市场机会和空白
        5. 风险提示 - 需要关注的市场风险
        6. 进入建议 - 如适用，提供市场进入建议
        
        使用搜索工具获取最新市场数据支撑分析。
        """,
        expected_output="一份全面的市场分析报告，包含市场概况、竞争分析、机会识别和建议",
        agent=agent,
    )
