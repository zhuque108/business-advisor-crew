"""
对话接口模块
管理用户输入输出和对话循环
"""
from typing import Optional, List
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
import questionary
from loguru import logger

from .memory import MemoryManager
from .intent_classifier import IntentClassifier
from .response import ResponseFormatter


class ChatInterface:
    """对话接口"""
    
    def __init__(self):
        self.console = Console()
        self.memory = MemoryManager()
        self.intent_classifier = IntentClassifier()
        self.response_formatter = ResponseFormatter()
        self.session_id: Optional[str] = None
    
    def start(self):
        """启动对话"""
        self._show_welcome()
        
        # 创建新会话
        self.session_id = self.memory.create_session()
        
        while True:
            try:
                # 获取用户输入
                user_input = self._get_input()
                
                if not user_input:
                    continue
                
                # 处理退出命令
                if user_input.lower() in ["exit", "quit", "退出", "q"]:
                    self._show_goodbye()
                    break
                
                # 处理帮助命令
                if user_input.lower() in ["help", "帮助", "?"]:
                    self._show_help()
                    continue
                
                # 处理清空历史
                if user_input.lower() in ["clear", "清空"]:
                    self.memory.clear_history(self.session_id)
                    self.console.print("[green]对话历史已清空[/green]")
                    continue
                
                # 保存用户消息
                self.memory.add_message(self.session_id, "user", user_input)
                
                # 处理用户输入
                response = self._process_input(user_input)
                
                # 保存助手响应
                self.memory.add_message(self.session_id, "assistant", response)
                
                # 显示响应
                self._show_response(response)
                
            except KeyboardInterrupt:
                self._show_goodbye()
                break
            except Exception as e:
                logger.error(f"对话处理错误: {e}")
                self.console.print(f"[red]发生错误: {str(e)}[/red]")
    
    def _get_input(self) -> str:
        """获取用户输入"""
        return questionary.text(
            "你:",
            qmark="",
            style=questionary.Style([
                ("question", "fg:#00ff00 bold"),
                ("answer", "fg:#ffffff"),
            ])
        ).ask() or ""
    
    def _process_input(self, user_input: str) -> str:
        """处理用户输入"""
        # 获取对话历史
        history = self.memory.get_history(self.session_id)
        
        # 意图识别
        intent = self.intent_classifier.classify(user_input, history)
        
        # 根据意图选择处理方式
        if intent["mode"] == "quick":
            from crews.quick_crew import QuickCrew
            crew = QuickCrew()
            result = crew.run(intent["agent"], user_input)
        else:
            from crews.deep_crew import DeepCrew
            crew = DeepCrew()
            result = crew.run(intent["agents"], user_input)
        
        return self.response_formatter.format(result, intent)
    
    def _show_welcome(self):
        """显示欢迎信息"""
        welcome_text = """
# Business Advisor Crew

多智能体商业助手系统 - 您的AI商业顾问团队

支持场景:
• 商业战略规划
• 市场分析研究
• 产品策略制定
• 增长运营优化
• 财务分析评估

输入 **help** 查看帮助，输入 **exit** 退出
        """
        self.console.print(Panel(Markdown(welcome_text), border_style="blue"))
    
    def _show_goodbye(self):
        """显示退出信息"""
        self.console.print("\n[blue]感谢使用 Business Advisor Crew，再见！[/blue]")
    
    def _show_help(self):
        """显示帮助信息"""
        help_text = """
## 使用指南

### 快速问答
直接提问，系统会自动识别意图并快速回答
```
CAC怎么计算？
SaaS行业的LTV/CAC比例多少合适？
```

### 深度分析
需要多维度分析的问题会触发多智能体协作
```
帮我分析竞品A的定价策略
做一个SaaS产品的市场分析报告
```

### 命令
- `help` / `帮助` - 显示帮助
- `clear` / `清空` - 清空对话历史
- `exit` / `退出` - 退出程序
        """
        self.console.print(Panel(Markdown(help_text), title="帮助", border_style="green"))
    
    def _show_response(self, response: str):
        """显示响应"""
        self.console.print("\n")
        self.console.print(Panel(Markdown(response), title="助手", border_style="cyan"))
