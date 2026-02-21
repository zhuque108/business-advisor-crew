"""
快速问答模式
单智能体秒级响应
"""
from crewai import Crew, Task
from typing import Dict, Any, List
from loguru import logger

from config import get_settings
from agents import (
    create_strategist_agent,
    create_market_analyst_agent,
    create_user_researcher_agent,
    create_product_manager_agent,
    create_growth_operator_agent,
    create_retention_operator_agent,
    create_marketing_expert_agent,
    create_finance_analyst_agent,
    create_data_analyst_agent,
)


class QuickCrew:
    """快速问答模式 - 单代理直接回答"""
    
    AGENT_MAP = {
        "strategist": create_strategist_agent,
        "market_analyst": create_market_analyst_agent,
        "user_researcher": create_user_researcher_agent,
        "product_manager": create_product_manager_agent,
        "growth_operator": create_growth_operator_agent,
        "retention_operator": create_retention_operator_agent,
        "marketing_expert": create_marketing_expert_agent,
        "finance_analyst": create_finance_analyst_agent,
        "data_analyst": create_data_analyst_agent,
    }
    
    def __init__(self):
        self.settings = get_settings()
    
    def run(self, agent_id: str, question: str, context: str = "") -> str:
        """执行快速问答"""
        try:
            # 获取代理创建函数
            agent_creator = self.AGENT_MAP.get(agent_id, create_strategist_agent)
            agent = agent_creator()
            
            # 创建任务
            task = Task(
                description=f"""
                请回答以下问题:
                
                {question}
                
                {f"背景信息: {context}" if context else ""}
                
                要求:
                1. 回答简洁明了，直接针对问题
                2. 如涉及计算，请给出具体公式和结果
                3. 如涉及定义，请给出清晰解释和示例
                4. 如涉及建议，请给出可操作的具体建议
                """,
                expected_output="简洁、准确、实用的回答",
                agent=agent,
            )
            
            # 创建并执行Crew
            crew = Crew(
                agents=[agent],
                tasks=[task],
                verbose=self.settings.crew_verbose,
            )
            
            result = crew.kickoff()
            logger.info(f"QuickCrew完成，使用代理: {agent_id}")
            
            return str(result)
            
        except Exception as e:
            logger.error(f"QuickCrew执行错误: {e}")
            return f"抱歉，处理问题时出现错误: {str(e)}"
