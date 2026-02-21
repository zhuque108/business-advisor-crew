"""
报告生成任务
"""
from crewai import Task
from typing import Optional


def create_report_task(description: str, agent, report_type: str = "market_analysis") -> Task:
    """创建报告生成任务"""
    return Task(
        description=f"""
        根据以下需求生成分析报告:
        
        {description}
        
        请完成以下工作:
        1. 信息收集 - 收集分析所需的背景信息
        2. 结构规划 - 规划报告结构和章节
        3. 内容撰写 - 撰写各章节内容
        4. 结论提炼 - 提炼核心发现和建议
        5. 格式优化 - 确保报告格式清晰易读
        6. 文件保存 - 将报告保存为Markdown文件
        
        使用报告生成工具创建结构化报告。
        报告类型: {report_type}
        """,
        expected_output="一份结构完整、内容详实的Markdown格式分析报告",
        agent=agent,
    )
