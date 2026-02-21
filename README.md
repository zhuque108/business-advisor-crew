# Business Advisor Crew

多智能体商业助手系统 - 基于 CrewAI 架构的 AI 商业顾问团队

## 功能特点

- **Chat层**: 对话接口、意图识别、上下文管理、响应格式化
- **Flow层**: 管理分析流程（意图分发→快速问答/深度分析→响应返回）
- **Crew层**: 9个专业智能体协作，覆盖商业全链路
- **双模式支持**: 快速问答（单代理秒级响应）+ 深度分析（多代理协作）
- **多轮对话**: 支持追问、深入分析、上下文关联

## 9大专业智能体

| 智能体 | 角色 | 核心能力 |
|--------|------|----------|
| 商业战略师 | 战略规划 | SWOT分析、商业模式设计、战略方向制定 |
| 市场分析师 | 市场研究 | 市场调研、竞品分析、行业趋势洞察 |
| 用户研究员 | 用户洞察 | 用户需求分析、用户画像、行为研究 |
| 产品经理 | 产品规划 | 功能设计、需求分析、产品路线图 |
| 增长运营 | 用户增长 | 获客策略、激活优化、增长实验 |
| 用户运营 | 用户留存 | 留存策略、会员体系、LTV优化 |
| 营销专家 | 营销策略 | 品牌定位、推广方案、渠道策略 |
| 财务分析师 | 财务分析 | ROI/LTV/CAC计算、财务建模 |
| 数据分析师 | 数据洞察 | 指标监控、数据分析、报告生成 |

## 7大工具集

| 工具 | 功能 |
|------|------|
| SearchTool | 网络搜索（市场调研、竞品分析） |
| ScrapeTool | 网页抓取（竞品信息、用户评论） |
| CalculatorTool | 财务计算（ROI、ARR、LTV、CAC） |
| FrameworkTool | 分析框架（SWOT、PEST、波特五力） |
| MetricsTool | 增长指标（DAU/MAU、留存率、NPS） |
| FileTool | 文件读写（报告保存、数据导入） |
| ReportTool | 报告生成（Markdown格式） |

## 快速开始

### 1. 安装依赖

```bash
cd business-advisor-crew
pip install -r requirements.txt
```

### 2. 配置环境变量

```bash
cp .env.example .env
# 编辑 .env 文件，配置 OPENAI_API_KEY
```

### 3. 运行程序

```bash
python src/main.py
```

## 使用示例

### 快速问答

```
你: CAC怎么计算？
助手: CAC（Customer Acquisition Cost，获客成本）计算公式为：
      CAC = (营销费用 + 销售费用) / 新增客户数
      例如：某月花费10万营销费用，获得100个新客户，CAC = 1000元/客户

你: LTV和CAC的比例多少合适？
助手: LTV:CAC的理想比例是3:1...
```

### 深度分析

```
你: 帮我分析一下SaaS行业的定价策略
助手: [Manager协调市场分析师、营销专家、产品经理]
      基于市场分析，SaaS行业主流定价策略包括：
      1. 分层定价（Free/Pro/Enterprise）
      2. 按用量计费
      3. Freemium模式
      ...

你: 对于一个新上线的B2B工具，你推荐哪种？
助手: 基于前面的分析，对于新上线B2B工具，建议采用...
```

## 项目结构

```
business-advisor-crew/
├── src/
│   ├── main.py              # 程序入口
│   ├── config/              # 配置管理
│   ├── chat/                # 对话层
│   │   ├── interface.py     # CLI接口
│   │   ├── memory.py        # 会话记忆
│   │   ├── intent_classifier.py  # 意图识别
│   │   └── response.py      # 响应格式化
│   ├── flows/               # 流程层
│   ├── crews/               # 智能体团队
│   │   ├── quick_crew.py    # 快速问答
│   │   └── deep_crew.py     # 深度分析
│   ├── agents/              # 9个专业智能体
│   ├── tasks/               # 6类任务定义
│   └── tools/               # 7个工具
├── output/                  # 输出目录
├── .env.example             # 环境变量示例
├── requirements.txt         # 依赖列表
└── README.md
```

## 技术栈

- **框架**: CrewAI
- **语言**: Python 3.10+
- **LLM**: OpenAI GPT-4o
- **配置**: Pydantic Settings
- **CLI**: Rich + Questionary
