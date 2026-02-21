"""
会话记忆模块
管理对话历史和上下文
"""
from typing import Dict, List, Optional
from datetime import datetime
from dataclasses import dataclass, field
import uuid
from loguru import logger


@dataclass
class Message:
    """消息数据类"""
    role: str  # user, assistant, system
    content: str
    timestamp: datetime = field(default_factory=datetime.now)


@dataclass
class Session:
    """会话数据类"""
    session_id: str
    created_at: datetime = field(default_factory=datetime.now)
    messages: List[Message] = field(default_factory=list)
    metadata: Dict = field(default_factory=dict)


class MemoryManager:
    """会话记忆管理器"""
    
    def __init__(self, max_history_turns: int = 10):
        self.max_history_turns = max_history_turns
        self.sessions: Dict[str, Session] = {}
    
    def create_session(self) -> str:
        """创建新会话"""
        session_id = str(uuid.uuid4())[:8]
        self.sessions[session_id] = Session(session_id=session_id)
        logger.info(f"创建新会话: {session_id}")
        return session_id
    
    def get_session(self, session_id: str) -> Optional[Session]:
        """获取会话"""
        return self.sessions.get(session_id)
    
    def add_message(self, session_id: str, role: str, content: str) -> bool:
        """添加消息到会话"""
        session = self.get_session(session_id)
        if not session:
            logger.error(f"会话不存在: {session_id}")
            return False
        
        message = Message(role=role, content=content)
        session.messages.append(message)
        
        # 限制历史长度
        if len(session.messages) > self.max_history_turns * 2:
            session.messages = session.messages[-self.max_history_turns * 2:]
        
        return True
    
    def get_history(self, session_id: str) -> List[Dict[str, str]]:
        """获取对话历史"""
        session = self.get_session(session_id)
        if not session:
            return []
        
        return [{"role": msg.role, "content": msg.content} for msg in session.messages]
    
    def get_last_n_messages(self, session_id: str, n: int = 5) -> List[Dict[str, str]]:
        """获取最近N条消息"""
        history = self.get_history(session_id)
        return history[-n:] if len(history) > n else history
    
    def clear_history(self, session_id: str) -> bool:
        """清空对话历史"""
        session = self.get_session(session_id)
        if not session:
            return False
        
        session.messages = []
        return True
    
    def get_context_summary(self, session_id: str) -> str:
        """获取上下文摘要"""
        history = self.get_history(session_id)
        if not history:
            return "无历史对话"
        
        summary_parts = []
        for msg in history[-6:]:  # 最近3轮对话
            role = "用户" if msg["role"] == "user" else "助手"
            content = msg["content"][:100] + "..." if len(msg["content"]) > 100 else msg["content"]
            summary_parts.append(f"{role}: {content}")
        
        return "\n".join(summary_parts)
