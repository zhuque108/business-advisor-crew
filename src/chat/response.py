"""
响应格式化模块
格式化智能体响应，支持追问和Markdown输出
"""
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from datetime import datetime


@dataclass
class ResponseContext:
    """响应上下文"""
    mode: str  # quick or deep
    intent_type: str
    agents_used: List[str]
    timestamp: datetime
    metadata: Dict = None


class ResponseFormatter:
    """响应格式化器"""
    
    def format(self, result: Any, intent: Dict) -> str:
        """格式化响应结果"""
        mode = intent.get("mode", "quick")
        
        if mode == "quick":
            return self._format_quick_response(result, intent)
        else:
            return self._format_deep_response(result, intent)
    
    def _format_quick_response(self, result: Any, intent: Dict) -> str:
        """格式化快速问答响应"""
        agent = intent.get("agent", "strategist")
        content = self._extract_content(result)
        
        response = f"{content}\n\n"
        response += f"---\n"
        response += f"*由 {self._get_agent_name(agent)} 提供*"
        
        return response
    
    def _format_deep_response(self, result: Any, intent: Dict) -> str:
        """格式化深度分析响应"""
        agents = intent.get("agents", [])
        content = self._extract_content(result)
        
        response = f"{content}\n\n"
        response += f"---\n"
        response += f"*协作智能体: {', '.join([self._get_agent_name(a) for a in agents])}*\n"
        response += f"*您可以继续追问以深入分析*"
        
        return response
    
    def _extract_content(self, result: Any) -> str:
        """从结果中提取内容"""
        if isinstance(result, str):
            return result
        elif isinstance(result, dict):
            return result.get("output", result.get("result", str(result)))
        elif hasattr(result, "raw"):
            return result.raw
        else:
            return str(result)
    
    def _get_agent_name(self, agent_id: str) -> str:
        """获取智能体中文名称"""
        names = {
            "strategist": "商业战略师",
            "market_analyst": "市场分析师",
            "user_researcher": "用户研究员",
            "product_manager": "产品经理",
            "growth_operator": "增长运营",
            "retention_operator": "用户运营",
            "marketing_expert": "营销专家",
            "finance_analyst": "财务分析师",
            "data_analyst": "数据分析师",
        }
        return names.get(agent_id, agent_id)
    
    def format_error(self, error: str) -> str:
        """格式化错误响应"""
        return f"抱歉，处理过程中出现错误:\n```\n{error}\n```\n请尝试重新提问或简化您的问题。"
    
    def format_clarification(self, question: str) -> str:
        """格式化澄清问题"""
        return f"为了更好地回答您的问题，请提供更多信息:\n\n{question}"
