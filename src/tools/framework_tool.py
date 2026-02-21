"""
分析框架工具
提供SWOT、PEST、波特五力、商业模式画布等分析框架
"""
from typing import Type, Dict, List, ClassVar
from pydantic import BaseModel, Field
from crewai.tools import BaseTool
import json


class FrameworkToolInput(BaseModel):
    """框架工具输入"""
    framework_type: str = Field(..., description="框架类型: swot, pest, porter, business_canvas")
    context: str = Field(default="", description="分析背景信息")


class FrameworkTool(BaseTool):
    """商业分析框架工具"""
    
    name: str = "framework"
    description: str = "提供SWOT、PEST、波特五力、商业模式画布等分析框架模板"
    args_schema: Type[BaseModel] = FrameworkToolInput
    
    FRAMEWORKS: ClassVar[Dict] = {
        "swot": {
            "name": "SWOT分析",
            "description": "分析企业优势、劣势、机会和威胁",
            "dimensions": {
                "Strengths (优势)": "内部积极因素：核心竞争力、资源优势、品牌价值等",
                "Weaknesses (劣势)": "内部消极因素：资源不足、能力短板、流程问题等",
                "Opportunities (机会)": "外部积极因素：市场增长、政策支持、技术进步等",
                "Threats (威胁)": "外部消极因素：竞争加剧、政策变化、市场萎缩等"
            }
        },
        "pest": {
            "name": "PEST分析",
            "description": "分析宏观环境的政治、经济、社会、技术因素",
            "dimensions": {
                "Political (政治)": "政策法规、政府态度、贸易政策、税收政策等",
                "Economic (经济)": "经济增长、利率汇率、通胀水平、消费能力等",
                "Social (社会)": "人口结构、文化习惯、生活方式、消费观念等",
                "Technological (技术)": "技术发展、创新能力、研发投入、专利保护等"
            }
        },
        "porter": {
            "name": "波特五力分析",
            "description": "分析行业竞争格局的五种力量",
            "dimensions": {
                "供应商议价能力": "供应商数量、替代品、转换成本、集中度等",
                "购买者议价能力": "买家数量、替代品、价格敏感度、转换成本等",
                "新进入者威胁": "进入壁垒、规模经济、品牌忠诚度、资本需求等",
                "替代品威胁": "替代品价格、性能、转换意愿等",
                "现有竞争者竞争": "竞争者数量、行业增长、产品差异、退出壁垒等"
            }
        },
        "business_canvas": {
            "name": "商业模式画布",
            "description": "9要素商业模式分析框架",
            "dimensions": {
                "客户细分": "目标客户群体是谁？为谁创造价值？",
                "价值主张": "为客户解决什么问题？提供什么价值？",
                "渠道通路": "如何触达客户？销售渠道有哪些？",
                "客户关系": "如何维系客户？关系类型是什么？",
                "收入来源": "客户愿意为什么付费？收入模式是什么？",
                "核心资源": "商业模式需要什么资源？",
                "关键业务": "商业模式需要什么活动？",
                "重要合作": "谁是关键合作伙伴？",
                "成本结构": "主要成本驱动因素是什么？"
            }
        }
    }
    
    def _run(self, framework_type: str, context: str = "") -> str:
        """执行框架分析"""
        framework_type = framework_type.lower()
        
        if framework_type not in self.FRAMEWORKS:
            available = ", ".join(self.FRAMEWORKS.keys())
            return f"未知的框架类型: {framework_type}\n可用框架: {available}"
        
        framework = self.FRAMEWORKS[framework_type]
        
        output = f"# {framework['name']}\n\n"
        output += f"**说明**: {framework['description']}\n\n"
        
        if context:
            output += f"**分析背景**: {context}\n\n"
        
        output += "## 分析维度\n\n"
        
        for dimension, guide in framework["dimensions"].items():
            output += f"### {dimension}\n{guide}\n\n"
        
        output += "---\n*请根据以上框架进行系统分析*"
        
        return output
