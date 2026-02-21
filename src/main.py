"""
Business Advisor Crew - 主程序入口
多智能体商业助手系统
"""
import os
import sys
import warnings
from pathlib import Path
from loguru import logger
from dotenv import load_dotenv

# 过滤 LiteLLM 与 Pydantic 兼容性警告
warnings.filterwarnings(
    "ignore",
    message="Pydantic serializer warnings",
    category=UserWarning,
)

# 添加src到路径
sys.path.insert(0, str(Path(__file__).parent))

from chat.interface import ChatInterface
from config import get_settings


def setup_logging():
    """配置日志"""
    settings = get_settings()
    
    # 创建日志目录
    log_dir = Path("./logs")
    log_dir.mkdir(exist_ok=True)
    
    # 配置loguru
    logger.remove()  # 移除默认处理器
    
    # 控制台输出
    logger.add(
        sys.stdout,
        level=settings.log_level,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        colorize=True,
    )
    
    # 文件输出
    logger.add(
        log_dir / "app_{time:YYYY-MM-DD}.log",
        rotation="00:00",
        retention="7 days",
        level="DEBUG",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    )


def check_environment():
    """检查环境配置"""
    settings = get_settings()
    
    if not settings.openai_api_key:
        logger.warning("未配置 OPENAI_API_KEY 环境变量")
        print("\n请创建 .env 文件并配置 API 密钥:")
        print("  OPENAI_API_KEY=your-api-key-here\n")
        return False
    
    return True


def main():
    """主函数"""
    # 加载环境变量
    load_dotenv()
    
    # 配置日志
    setup_logging()
    
    logger.info("启动 Business Advisor Crew")
    
    # 检查环境
    if not check_environment():
        return
    
    # 创建输出目录
    output_dir = Path("./output")
    output_dir.mkdir(exist_ok=True)
    
    # 启动对话界面
    try:
        interface = ChatInterface()
        interface.start()
    except KeyboardInterrupt:
        logger.info("用户中断")
    except Exception as e:
        logger.error(f"程序异常: {e}")
        raise
    finally:
        logger.info("程序退出")


if __name__ == "__main__":
    main()
