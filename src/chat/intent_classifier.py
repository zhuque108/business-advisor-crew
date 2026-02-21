"""
意图识别模块
识别用户意图，决定快速问答或深度分析
"""
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
from loguru import logger


class IntentType(Enum):
    """意图类型"""
    # 快速问答类
    DEFINITION = "definition"        # 定义解释
    CALCULATION = "calculation"       # 计算问题
    COMPARISON = "comparison"         # 简单比较
    BEST_PRACTICE = "best_practice"   # 最佳实践
    
    # 深度分析类
    MARKET_ANALYSIS = "market_analysis"    # 市场分析
    STRATEGY = "strategy"                  # 战略规划
    COMPETITIVE = "competitive"            # 竞品分析
    PRODUCT = "product"                    # 产品规划
    GROWTH = "growth"                      # 增长策略
    FINANCE = "finance"                    # 财务分析
    REPORT = "report"                      # 报告生成


@dataclass
class IntentResult:
    """意图识别结果"""
    intent_type: IntentType
    mode: str  # "quick" or "deep"
    agent: Optional[str] = None  # 快速模式使用的代理
    agents: Optional[List[str]] = None  # 深度模式使用的代理列表
    confidence: float = 0.0
    context_needed: bool = False


class IntentClassifier:
    """意图识别器"""
    
    # 关键词映射
    QUICK_KEYWORDS = {
        "definition": ["什么是", "定义", "意思", "解释", "介绍", "怎么理解"],
        "calculation": ["怎么算", "如何计算", "公式", "计算方法", "怎么求"],
        "comparison": ["区别", "差异", "对比", "比较", "哪个好"],
        "best_practice": ["最佳实践", "建议", "应该", "如何做", "怎么", "方法"],
    }
    
    DEEP_KEYWORDS = {
        "market_analysis": ["市场分析", "市场调研", "行业分析", "市场规模", "市场趋势"],
        "strategy": ["战略", "规划", "方向", "商业模式", "发展策略"],
        "competitive": ["竞品", "竞争对手", "竞争分析", "定价策略"],
        "product": ["产品规划", "产品设计", "功能设计", "需求分析", "产品策略"],
        "growth": ["增长", "获客", "留存", "转化", "增长策略", "用户增长"],
        "finance": ["财务分析", "盈利", "成本分析", "预算", "投资回报"],
        "report": ["报告", "生成报告", "分析报告", "调研报告"],
    }
    
    # 意图到代理的映射
    INTENT_AGENT_MAP = {
        IntentType.DEFINITION: "finance_analyst",
        IntentType.CALCULATION: "finance_analyst",
        IntentType.COMPARISON: "market_analyst",
        IntentType.BEST_PRACTICE: "strategist",
        IntentType.MARKET_ANALYSIS: ["market_analyst", "marketing_expert"],
        IntentType.STRATEGY: ["strategist", "product_manager"],
        IntentType.COMPETITIVE: ["market_analyst", "marketing_expert", "product_manager"],
        IntentType.PRODUCT: ["product_manager", "user_researcher"],
        IntentType.GROWTH: ["growth_operator", "retention_operator"],
        IntentType.FINANCE: ["finance_analyst", "data_analyst"],
        IntentType.REPORT: ["data_analyst", "strategist"],
    }
    
    def classify(self, user_input: str, history: List[Dict[str, str]] = None) -> Dict:
        """分类用户意图"""
        user_input = user_input.lower().strip()
        
        # 检查是否需要上下文
        context_needed = self._check_context_need(user_input, history or [])
        
        # 先检查深度分析关键词
        for intent_name, keywords in self.DEEP_KEYWORDS.items():
            if any(kw in user_input for kw in keywords):
                intent_type = IntentType[intent_name.upper()]
                agents = self.INTENT_AGENT_MAP[intent_type]
                return {
                    "mode": "deep",
                    "intent_type": intent_type.value,
                    "agents": agents if isinstance(agents, list) else [agents],
                    "confidence": 0.8,
                    "context_needed": context_needed,
                }
        
        # 再检查快速问答关键词
        for intent_name, keywords in self.QUICK_KEYWORDS.items():
            if any(kw in user_input for kw in keywords):
                intent_type = IntentType[intent_name.upper()]
                agent = self.INTENT_AGENT_MAP[intent_type]
                return {
                    "mode": "quick",
                    "intent_type": intent_type.value,
                    "agent": agent,
                    "confidence": 0.7,
                    "context_needed": context_needed,
                }
        
        # 默认处理：根据问题长度判断
        if len(user_input) > 50:
            return {
                "mode": "deep",
                "intent_type": "strategy",
                "agents": ["strategist", "market_analyst"],
                "confidence": 0.5,
                "context_needed": context_needed,
            }
        else:
            return {
                "mode": "quick",
                "intent_type": "best_practice",
                "agent": "strategist",
                "confidence": 0.5,
                "context_needed": context_needed,
            }
    
    def _check_context_need(self, user_input: str, history: List[Dict[str, str]]) -> bool:
        """检查是否需要上下文"""
        context_indicators = ["继续", "接着", "刚才", "之前", "上面", "那个"]
        return any(indicator in user_input for indicator in context_indicators) and len(history) > 0
