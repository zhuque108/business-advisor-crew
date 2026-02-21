"""
搜索工具
使用 DuckDuckGo 进行网络搜索
"""
from typing import Type
from pydantic import BaseModel, Field
from crewai.tools import BaseTool
from duckduckgo_search import DDGS


class SearchToolInput(BaseModel):
    """搜索工具输入"""
    query: str = Field(..., description="搜索查询词")
    max_results: int = Field(default=5, description="最大返回结果数")


class SearchTool(BaseTool):
    """网络搜索工具"""
    
    name: str = "search"
    description: str = "搜索互联网获取市场调研、竞品分析、行业趋势等信息"
    args_schema: Type[BaseModel] = SearchToolInput
    
    def _run(self, query: str, max_results: int = 5) -> str:
        """执行搜索"""
        try:
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=max_results))
            
            if not results:
                return f"未找到关于 '{query}' 的搜索结果"
            
            output = []
            for i, r in enumerate(results, 1):
                output.append(f"【结果 {i}】\n标题: {r.get('title', 'N/A')}\n链接: {r.get('href', 'N/A')}\n摘要: {r.get('body', 'N/A')}\n")
            
            return "\n".join(output)
        except Exception as e:
            return f"搜索出错: {str(e)}"
