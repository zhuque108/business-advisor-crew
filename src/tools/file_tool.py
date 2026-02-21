"""
文件读写工具
用于报告保存和数据导入
"""
from typing import Type
from pydantic import BaseModel, Field
from crewai.tools import BaseTool
import os
from pathlib import Path
from datetime import datetime


class FileToolInput(BaseModel):
    """文件工具输入"""
    operation: str = Field(..., description="操作类型: read, write, append")
    filename: str = Field(..., description="文件名")
    content: str = Field(default="", description="写入内容(写入/追加时需要)")


class FileTool(BaseTool):
    """文件读写工具"""
    
    name: str = "file"
    description: str = "读写文件，用于保存报告和导入数据"
    args_schema: Type[BaseModel] = FileToolInput
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.output_dir = Path("./output")
        self.output_dir.mkdir(exist_ok=True)
    
    def _run(self, operation: str, filename: str, content: str = "") -> str:
        """执行文件操作"""
        try:
            filepath = self.output_dir / filename
            
            if operation == "read":
                return self._read_file(filepath)
            elif operation == "write":
                return self._write_file(filepath, content)
            elif operation == "append":
                return self._append_file(filepath, content)
            else:
                return f"未知操作: {operation}，支持: read, write, append"
        except Exception as e:
            return f"文件操作出错: {str(e)}"
    
    def _read_file(self, filepath: Path) -> str:
        """读取文件"""
        if not filepath.exists():
            return f"文件不存在: {filepath}"
        
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        
        return f"文件内容:\n{content}"
    
    def _write_file(self, filepath: Path, content: str) -> str:
        """写入文件"""
        # 添加时间戳
        header = f"# 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(header + content)
        
        return f"文件已保存: {filepath}"
    
    def _append_file(self, filepath: Path, content: str) -> str:
        """追加文件"""
        with open(filepath, "a", encoding="utf-8") as f:
            f.write(f"\n\n---\n{content}")
        
        return f"内容已追加: {filepath}"
