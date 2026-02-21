"""
财务计算工具
计算ROI、ARR、LTV、CAC、Payback等指标
"""
from typing import Type, Dict, Any
from pydantic import BaseModel, Field
from crewai.tools import BaseTool
import json


class CalculatorToolInput(BaseModel):
    """计算工具输入"""
    calculation_type: str = Field(..., description="计算类型: roi, arr, ltv, cac, payback, ltv_cac_ratio")
    params: Dict[str, float] = Field(..., description="计算参数")


class CalculatorTool(BaseTool):
    """财务计算工具"""
    
    name: str = "calculator"
    description: str = "计算财务指标: ROI、ARR、LTV、CAC、回本周期等"
    args_schema: Type[BaseModel] = CalculatorToolInput
    
    def _run(self, calculation_type: str, params: Dict[str, float]) -> str:
        """执行计算"""
        try:
            result = self._calculate(calculation_type, params)
            return json.dumps(result, ensure_ascii=False, indent=2)
        except Exception as e:
            return f"计算出错: {str(e)}"
    
    def _calculate(self, calc_type: str, params: Dict[str, float]) -> Dict[str, Any]:
        """根据类型执行计算"""
        
        if calc_type == "roi":
            # ROI = (收益 - 成本) / 成本 * 100%
            revenue = params.get("revenue", 0)
            cost = params.get("cost", 0)
            if cost == 0:
                return {"error": "成本不能为0"}
            roi = (revenue - cost) / cost * 100
            return {
                "type": "ROI (投资回报率)",
                "formula": "(收益 - 成本) / 成本 × 100%",
                "params": params,
                "result": f"{roi:.2f}%",
                "interpretation": "ROI > 0 表示盈利，ROI < 0 表示亏损"
            }
        
        elif calc_type == "arr":
            # ARR = MRR × 12
            mrr = params.get("mrr", 0)
            arr = mrr * 12
            return {
                "type": "ARR (年度经常性收入)",
                "formula": "MRR × 12",
                "params": params,
                "result": f"¥{arr:,.2f}",
                "interpretation": "ARR是SaaS企业核心收入指标"
            }
        
        elif calc_type == "ltv":
            # LTV = ARPU × 平均客户生命周期
            arpu = params.get("arpu", 0)
            lifespan = params.get("avg_lifespan_months", 12)
            ltv = arpu * lifespan
            return {
                "type": "LTV (客户生命周期价值)",
                "formula": "ARPU × 平均客户生命周期",
                "params": params,
                "result": f"¥{ltv:,.2f}",
                "interpretation": "LTV应至少是CAC的3倍"
            }
        
        elif calc_type == "cac":
            # CAC = (营销费用 + 销售费用) / 新客户数
            marketing_cost = params.get("marketing_cost", 0)
            sales_cost = params.get("sales_cost", 0)
            new_customers = params.get("new_customers", 1)
            if new_customers == 0:
                return {"error": "新客户数不能为0"}
            cac = (marketing_cost + sales_cost) / new_customers
            return {
                "type": "CAC (获客成本)",
                "formula": "(营销费用 + 销售费用) / 新客户数",
                "params": params,
                "result": f"¥{cac:,.2f}",
                "interpretation": "CAC越低越好，需与LTV对比分析"
            }
        
        elif calc_type == "payback":
            # 回本周期 = CAC / (ARPU × 毛利率)
            cac = params.get("cac", 0)
            arpu = params.get("arpu", 0)
            margin = params.get("gross_margin", 0.7)
            if arpu * margin == 0:
                return {"error": "ARPU或毛利率不能为0"}
            payback_months = cac / (arpu * margin)
            return {
                "type": "Payback Period (回本周期)",
                "formula": "CAC / (ARPU × 毛利率)",
                "params": params,
                "result": f"{payback_months:.1f} 个月",
                "interpretation": "SaaS理想回本周期为12个月以内"
            }
        
        elif calc_type == "ltv_cac_ratio":
            # LTV/CAC 比率
            ltv = params.get("ltv", 0)
            cac = params.get("cac", 0)
            if cac == 0:
                return {"error": "CAC不能为0"}
            ratio = ltv / cac
            return {
                "type": "LTV/CAC Ratio (客户价值比)",
                "formula": "LTV / CAC",
                "params": params,
                "result": f"{ratio:.2f}",
                "interpretation": "理想比率为3:1，>5表示获客投入不足，<3表示获客效率低"
            }
        
        else:
            return {"error": f"未知的计算类型: {calc_type}，支持: roi, arr, ltv, cac, payback, ltv_cac_ratio"}
