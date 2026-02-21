"""
网页抓取工具
抓取网页内容进行分析
"""
from typing import Type
from pydantic import BaseModel, Field
from crewai.tools import BaseTool
import requests
from bs4 import BeautifulSoup


class ScrapeToolInput(BaseModel):
    """抓取工具输入"""
    url: str = Field(..., description="要抓取的网页URL")


class ScrapeTool(BaseTool):
    """网页内容抓取工具"""
    
    name: str = "scrape"
    description: str = "抓取网页内容，用于获取竞品信息、用户评论等详细数据"
    args_schema: Type[BaseModel] = ScrapeToolInput
    
    def _run(self, url: str) -> str:
        """执行抓取"""
        try:
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
            }
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, "lxml")
            
            # 移除脚本和样式
            for element in soup(["script", "style", "nav", "footer", "header"]):
                element.decompose()
            
            # 获取文本
            text = soup.get_text(separator="\n", strip=True)
            
            # 限制长度
            if len(text) > 5000:
                text = text[:5000] + "\n... (内容已截断)"
            
            return f"网页内容:\n{text}"
        except Exception as e:
            return f"抓取出错: {str(e)}"
