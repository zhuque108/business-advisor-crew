"""
增长指标工具
计算DAU/MAU、留存率、转化率、NPS等增长指标
"""
from typing import Type, Dict, Any
from pydantic import BaseModel, Field
from crewai.tools import BaseTool
import json


class MetricsToolInput(BaseModel):
    """指标工具输入"""
    metric_type: str = Field(..., description="指标类型: dau_mau, retention, conversion, nps, churn, arpu")
    params: Dict[str, float] = Field(..., description="计算参数")


class MetricsTool(BaseTool):
    """增长指标计算工具"""
    
    name: str = "metrics"
    description: str = "计算增长指标: DAU/MAU、留存率、转化率、NPS、流失率、ARPU等"
    args_schema: Type[BaseModel] = MetricsToolInput
    
    def _run(self, metric_type: str, params: Dict[str, float]) -> str:
        """执行计算"""
        try:
            result = self._calculate(metric_type, params)
            return json.dumps(result, ensure_ascii=False, indent=2)
        except Exception as e:
            return f"计算出错: {str(e)}"
    
    def _calculate(self, metric_type: str, params: Dict[str, float]) -> Dict[str, Any]:
        """根据类型执行计算"""
        
        if metric_type == "dau_mau":
            # DAU/MAU 比率（粘性指标）
            dau = params.get("dau", 0)
            mau = params.get("mau", 0)
            if mau == 0:
                return {"error": "MAU不能为0"}
            ratio = dau / mau * 100
            return {
                "type": "DAU/MAU (日活/月活比)",
                "formula": "DAU / MAU × 100%",
                "params": params,
                "result": f"{ratio:.2f}%",
                "interpretation": ">20%表示高粘性，>50%为极高频应用"
            }
        
        elif metric_type == "retention":
            # 留存率
            retained = params.get("retained_users", 0)
            cohort = params.get("cohort_size", 0)
            period = params.get("period_days", 7)
            if cohort == 0:
                return {"error": "同期群大小不能为0"}
            rate = retained / cohort * 100
            return {
                "type": f"{period}日留存率",
                "formula": "留存用户数 / 同期群用户数 × 100%",
                "params": params,
                "result": f"{rate:.2f}%",
                "interpretation": "次日留存>40%，7日>20%，30日>10%为健康水平"
            }
        
        elif metric_type == "conversion":
            # 转化率
            converted = params.get("converted_users", 0)
            total = params.get("total_users", 0)
            stage = params.get("stage_name", "目标转化")
            if total == 0:
                return {"error": "总用户数不能为0"}
            rate = converted / total * 100
            return {
                "type": f"{stage}转化率",
                "formula": "转化用户数 / 总用户数 × 100%",
                "params": params,
                "result": f"{rate:.2f}%",
                "interpretation": "转化率需结合行业基准对比分析"
            }
        
        elif metric_type == "nps":
            # NPS净推荐值
            promoters = params.get("promoters", 0)
            passives = params.get("passives", 0)
            detractors = params.get("detractors", 0)
            total = promoters + passives + detractors
            if total == 0:
                return {"error": "总样本数不能为0"}
            nps = (promoters - detractors) / total * 100
            return {
                "type": "NPS (净推荐值)",
                "formula": "(推荐者 - 贬损者) / 总样本 × 100",
                "params": params,
                "result": f"{nps:.1f}",
                "interpretation": "NPS>0为良好，>30为优秀，>70为卓越"
            }
        
        elif metric_type == "churn":
            # 流失率
            churned = params.get("churned_customers", 0)
            start_customers = params.get("start_customers", 0)
            new_customers = params.get("new_customers", 0)
            if start_customers == 0:
                return {"error": "期初客户数不能为0"}
            # 月流失率 = 流失客户 / 期初客户
            churn_rate = churned / start_customers * 100
            # 净流失率 = (流失 - 新增) / 期初
            net_churn = (churned - new_customers) / start_customers * 100
            return {
                "type": "客户流失率",
                "formula": "流失客户数 / 期初客户数 × 100%",
                "params": params,
                "result": {
                    "月流失率": f"{churn_rate:.2f}%",
                    "净流失率": f"{net_churn:.2f}%"
                },
                "interpretation": "SaaS月流失率<5%为健康，<2%为优秀"
            }
        
        elif metric_type == "arpu":
            # ARPU 每用户平均收入
            total_revenue = params.get("total_revenue", 0)
            total_users = params.get("total_users", 0)
            period = params.get("period", "月")
            if total_users == 0:
                return {"error": "用户数不能为0"}
            arpu = total_revenue / total_users
            return {
                "type": f"ARPU ({period}均用户收入)",
                "formula": "总收入 / 总用户数",
                "params": params,
                "result": f"¥{arpu:,.2f}",
                "interpretation": "ARPU用于评估变现能力，应持续优化提升"
            }
        
        else:
            return {"error": f"未知的指标类型: {metric_type}，支持: dau_mau, retention, conversion, nps, churn, arpu"}
