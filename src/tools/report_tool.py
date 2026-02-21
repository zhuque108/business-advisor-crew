"""
报告生成工具
生成Markdown格式的结构化报告
"""
from typing import Type, Dict, List, Optional, ClassVar
from pydantic import BaseModel, Field
from crewai.tools import BaseTool
from datetime import datetime
from pathlib import Path


class ReportToolInput(BaseModel):
    """报告工具输入"""
    report_type: str = Field(..., description="报告类型: market_analysis, strategy, product, growth, finance")
    title: str = Field(..., description="报告标题")
    sections: Dict[str, str] = Field(..., description="报告章节内容")
    save: bool = Field(default=True, description="是否保存到文件")


class ReportTool(BaseTool):
    """报告生成工具"""
    
    name: str = "report"
    description: str = "生成Markdown格式的结构化商业分析报告"
    args_schema: Type[BaseModel] = ReportToolInput
    
    REPORT_TEMPLATES: ClassVar[Dict] = {
        "market_analysis": {
            "name": "市场分析报告",
            "sections": ["市场概述", "竞品分析", "市场规模", "趋势分析", "机会与风险", "建议"]
        },
        "strategy": {
            "name": "战略规划报告",
            "sections": ["现状分析", "战略目标", "实施路径", "资源配置", "风险管理", "时间规划"]
        },
        "product": {
            "name": "产品规划报告",
            "sections": ["需求分析", "功能规划", "优先级排序", "开发计划", "验收标准", "迭代规划"]
        },
        "growth": {
            "name": "增长策略报告",
            "sections": ["增长现状", "增长杠杆", "实验设计", "预期效果", "资源需求", "执行计划"]
        },
        "finance": {
            "name": "财务分析报告",
            "sections": ["收入分析", "成本分析", "盈利能力", "现金流", "关键指标", "改进建议"]
        }
    }
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.output_dir = Path("./output/reports")
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def _run(self, report_type: str, title: str, sections: Dict[str, str], save: bool = True) -> str:
        """生成报告"""
        report_type = report_type.lower()
        
        if report_type not in self.REPORT_TEMPLATES:
            available = ", ".join(self.REPORT_TEMPLATES.keys())
            return f"未知的报告类型: {report_type}\n可用类型: {available}"
        
        template = self.REPORT_TEMPLATES[report_type]
        
        # 构建报告
        report_lines = []
        
        # 标题
        report_lines.append(f"# {title}")
        report_lines.append(f"\n> 报告类型: {template['name']}")
        report_lines.append(f"> 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report_lines.append("\n---\n")
        
        # 目录
        report_lines.append("## 目录\n")
        for i, section in enumerate(template["sections"], 1):
            report_lines.append(f"{i}. [{section}](#{section.lower().replace(' ', '-')})")
        report_lines.append("\n---\n")
        
        # 章节
        for section_name in template["sections"]:
            content = sections.get(section_name, "*待补充*")
            report_lines.append(f"## {section_name}\n")
            report_lines.append(content)
            report_lines.append("\n")
        
        # 页脚
        report_lines.append("\n---")
        report_lines.append("\n*本报告由 Business Advisor Crew 自动生成*")
        
        report_content = "\n".join(report_lines)
        
        # 保存文件
        if save:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{report_type}_{timestamp}.md"
            filepath = self.output_dir / filename
            
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(report_content)
            
            return f"报告已生成并保存: {filepath}\n\n{report_content}"
        
        return report_content
