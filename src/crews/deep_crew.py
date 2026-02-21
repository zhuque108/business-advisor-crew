"""
深度分析模式
多智能体协作分析
"""
from crewai import Crew, Task, Process
from typing import Dict, Any, List
from loguru import logger

from config import get_settings
from agents import (
    create_manager_agent,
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
from tasks import (
    create_strategy_task,
    create_market_task,
    create_product_task,
    create_growth_task,
    create_finance_task,
    create_report_task,
)


class DeepCrew:
    """深度分析模式 - 多代理协作"""
    
    AGENT_MAP = {
        "manager": create_manager_agent,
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
    
    TASK_MAP = {
        "strategy": create_strategy_task,
        "market": create_market_task,
        "product": create_product_task,
        "growth": create_growth_task,
        "finance": create_finance_task,
        "report": create_report_task,
    }
    
    def __init__(self):
        self.settings = get_settings()
    
    def run(self, agent_ids: List[str], question: str, context: str = "", task_type: str = "strategy") -> str:
        """执行深度分析"""
        try:
            # 创建代理
            agents = []
            for agent_id in agent_ids:
                if agent_id in self.AGENT_MAP:
                    agents.append(self.AGENT_MAP[agent_id]())
            
            if not agents:
                agents = [create_strategist_agent()]
            
            # 创建Manager代理进行协调
            manager = create_manager_agent()
            
            # 确定任务类型
            task_creator = self.TASK_MAP.get(task_type, create_strategy_task)
            
            # 为每个代理创建子任务
            tasks = []
            for i, agent in enumerate(agents):
                task = task_creator(
                    description=f"{question}\n\n请从你的专业角度进行分析。",
                    agent=agent
                )
                tasks.append(task)
            
            # 创建汇总任务
            summary_task = Task(
                description=f"""
                综合各专业代理的分析结果，形成最终回答:
                
                原始问题: {question}
                
                {f"背景信息: {context}" if context else ""}
                
                请整合以上各代理的分析，提供一份综合、连贯的回答。
                """,
                expected_output="综合各专业视角的完整分析报告",
                agent=manager,
            )
            tasks.append(summary_task)
            
            # 创建并执行Crew（使用层级模式）
            crew = Crew(
                agents=[manager] + agents,
                tasks=tasks,
                process=Process.hierarchical,
                manager_llm=self.settings.openai_model_name,
                verbose=self.settings.crew_verbose,
                memory=self.settings.crew_memory,
            )
            
            result = crew.kickoff()
            logger.info(f"DeepCrew完成，使用代理: {agent_ids}")
            
            return str(result)
            
        except Exception as e:
            logger.error(f"DeepCrew执行错误: {e}")
            return f"抱歉，深度分析时出现错误: {str(e)}"
