"""
助手流程控制
管理意图分发和响应处理
"""
from typing import Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum
from loguru import logger

from config import get_settings
from chat.memory import MemoryManager
from chat.intent_classifier import IntentClassifier
from chat.response import ResponseFormatter
from crews.quick_crew import QuickCrew
from crews.deep_crew import DeepCrew


class FlowState(Enum):
    """流程状态"""
    INIT = "init"
    CLASSIFYING = "classifying"
    PROCESSING = "processing"
    FORMATTING = "formatting"
    COMPLETE = "complete"
    ERROR = "error"


@dataclass
class FlowResult:
    """流程结果"""
    success: bool
    response: str
    state: FlowState
    metadata: Dict[str, Any] = None


class AdvisorFlow:
    """助手流程控制"""
    
    def __init__(self):
        self.settings = get_settings()
        self.memory = MemoryManager()
        self.classifier = IntentClassifier()
        self.formatter = ResponseFormatter()
        self.quick_crew = QuickCrew()
        self.deep_crew = DeepCrew()
    
    def process(self, user_input: str, session_id: Optional[str] = None) -> FlowResult:
        """处理用户输入"""
        try:
            # 初始化或获取会话
            if not session_id:
                session_id = self.memory.create_session()
            
            # 保存用户消息
            self.memory.add_message(session_id, "user", user_input)
            
            # 获取上下文
            history = self.memory.get_history(session_id)
            context = self.memory.get_context_summary(session_id)
            
            # 意图识别
            intent = self.classifier.classify(user_input, history)
            logger.info(f"意图识别结果: {intent}")
            
            # 根据模式执行
            if intent["mode"] == "quick":
                response = self._process_quick(user_input, intent, context)
            else:
                response = self._process_deep(user_input, intent, context)
            
            # 保存响应
            self.memory.add_message(session_id, "assistant", response)
            
            return FlowResult(
                success=True,
                response=response,
                state=FlowState.COMPLETE,
                metadata={
                    "session_id": session_id,
                    "intent": intent,
                }
            )
            
        except Exception as e:
            logger.error(f"流程处理错误: {e}")
            return FlowResult(
                success=False,
                response=f"处理过程中出现错误: {str(e)}",
                state=FlowState.ERROR,
            )
    
    def _process_quick(self, question: str, intent: Dict, context: str) -> str:
        """快速问答处理"""
        agent = intent.get("agent", "strategist")
        raw_response = self.quick_crew.run(agent, question, context)
        return self.formatter.format(raw_response, intent)
    
    def _process_deep(self, question: str, intent: Dict, context: str) -> str:
        """深度分析处理"""
        agents = intent.get("agents", ["strategist"])
        task_type = intent.get("intent_type", "strategy")
        raw_response = self.deep_crew.run(agents, question, context, task_type)
        return self.formatter.format(raw_response, intent)
    
    def get_history(self, session_id: str) -> list:
        """获取会话历史"""
        return self.memory.get_history(session_id)
    
    def clear_history(self, session_id: str) -> bool:
        """清空会话历史"""
        return self.memory.clear_history(session_id)
