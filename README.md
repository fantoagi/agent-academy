# Agent 学院 · AI Agent 从入门到精通（产品与应用视角）

一个面向产品经理与应用落地者的学院风 AI Agent 交互式学习平台。课程从通用技术架构出发，逐步进阶到上下文工程、交互体验设计与行业落地，并横向拓展主流平台、代码框架与开放协议（Dify、扣子 Coze、LangGraph、CrewAI、AutoGen、OpenAI Agents SDK、MCP、A2A）。

## 课程体系（5 大阶段 · 共 13 讲）
1. **第一阶段：入门基石**
   - 第 1 讲：从 Chatbot 到 AI Agent：产品边界与核心价值
   - 第 2 讲：Agent 通用五要素架构：大脑、规划、记忆、工具、行动
2. **第二阶段：通用架构拆解**
   - 第 3 讲：产品级 System Prompt 设计：角色、目标与边界约束
   - 第 4 讲：规划与推理范式：ReAct、Plan-and-Execute 与 Reflection
   - 第 5 讲：工具调用（Function Calling）与 RAG 知识库的分工
   - 第 6 讲：记忆系统设计：短期上下文、长期画像与隐私边界
3. **第三阶段：进阶与生产落地**
   - 第 7 讲：Multi-Agent 多智能体协作：何时拆分与四种经典模式
   - 第 8 讲：生产级落地：评估体系（Eval）、成本与安全护栏
4. **第四阶段：主流架构拓展**
   - 第 9 讲：主流架构拓展：MCP 开放协议与平台/框架全景选型
5. **第五阶段：高阶实战专题（v1.1 新增）**
   - 第 10 讲：上下文工程（Context Engineering）：治理 Agent 的工作记忆
   - 第 11 讲：Agentic UX：AI Agent 产品交互体验设计模式
   - 第 12 讲：跨智能体协同协议：MCP × A2A 全景视角
   - 第 13 讲：高频行业落地案例库：4 套从需求到验收的实战蓝图

## 核心交互功能
- **课程讲堂**：全 13 讲配齐核心心法卡片、产品对照矩阵、实战锦囊、即时随堂小测与本地进度打卡。
- **ReAct 模拟器**：3 个真实业务场景的单步/自动步进推理演示，同步高亮五要素架构状态与耗时/Token 观测。
- **实战演练场 & Workflow 编排**：支持自定义 System Prompt、挂载工具与节点开关模拟；内置演示引擎，并支持在页面右上角配置任意 OpenAI 兼容 HTTPS 大模型接口进行在线实测。
- **架构拓展与选型决策器**：4 维度交互式选型器 + Chart.js 能力雷达图 + 8 个主流平台/框架/协议（含 MCP 与 A2A）官方对比卡片。
- **产品实用工具箱（v1.2 新增）**：
  - **ROI 与 Token 成本计算器**：按日活、ReAct 步数、输入/输出 Token 与大小模型路由比例实时估算月账单与降本收益，附柱状对比图。
  - **安全护栏与 Prompt 注入攻防沙盒**：模拟直接越权套话、间接文档注入与提示词套取，自由开关 4 层安全护栏验证拦截效果。
  - **Eval 评测对比工作台**：内置 6 条产品边界测试用例，一键对比基础版与产品优化版 Prompt 的任务通过率、工具准确率与安全达标率。
  - **Agent PRD 辅助生成器**：填写核心业务参数与审批红线，实时生成《AI Agent 产品需求规格书》Markdown 草稿并支持一键复制或导出 `.md`。
- **结业考核**：8 道实战题自动评分与自定义署名电子结业证书。

## 目录结构
```text
agent-academy/
├── index.html             # Track 1 入门版主应用（纯前端，零构建依赖）
├── deep-dive.html         # Track 2 进阶深潜独立子页（14 讲 + 4 大工程实验室）
├── assets/
│   └── hero-banner.jpg    # 学院风主视觉插画
├── .gitignore
└── README.md
```

## 在线预览与部署（GitHub Pages）
进入仓库 **Settings → Pages**，在 **Build and deployment** 中选择 `Deploy from a branch`，分支选 `main`、目录选 `/ (root)` 并保存，即可通过 GitHub Pages 免费在线访问。


## Track 2：进阶深潜 · 底层机制、脚手架工程与生产系统（v2.0 新增 · `deep-dive.html`）
独立双轨子页，在不改动原 L1 入门课程的前提下，配套《深入理解 AI Agent》14 集中长视频课件（2026-12 一手信源核查版）：
1. **模块一：底层机制与工程可靠性（EP01–EP03）**：架构谱系与错误复利、100 行无状态循环与约束解码、Checkpoint 持久化与幂等防重。
2. **模块二：脚手架、工具与协议栈（EP04–EP07）**：ACI 与 Agentic RAG、CodeAct 与微虚拟机沙盒、GUI Computer Use 与全双工语音、AAIF 协议栈（MCP / Skills / A2A）。
3. **模块三：上下文、记忆与多智能体（EP08–EP11）**：上下文工程与 KV Cache 经济学、长运行 Harness、双时态记忆工程（Mem0 / Zep / Letta）、多智能体 Spawn-vs-Stay 权衡。
4. **模块四：演进、评测与生产终局（EP12–EP14）**：RLVR 与变薄的脚手架、评测科学（`pass@k` vs `pass^k` 与裁判校准）、OpenTelemetry GenAI + OWASP Agentic Top 10 (2026) + ADLC 飞轮。
5. **4 大交互式工程实验室 & ADLC 12 项上线清单**：KV Cache 成本模拟器、`pass@k` vs `pass^k` 剪刀差实验室、Spawn-vs-Stay 5 问决策器、OWASP 2026 四道防线演练器，以及支持一键导出 Markdown 的 ADLC 上线检查清单与进阶结业考核。

## 更新日志
- **v2.0**：新增独立双轨子页 `deep-dive.html`（Track 2：4 模块 14 讲深度工程课件、4 大交互式工程实验室、ADLC 12 项上线清单与进阶结业考核），原 L1 入门内容完整保留并在导航栏互通。
- **v1.2**：新增「产品工具箱」四大实用交互模块（ROI/Token 成本计算器、Prompt 注入攻防沙盒、Eval 评测对比工作台、Agent PRD 辅助生成器）。
- **v1.1**：新增第五阶段 4 节进阶实战课程（上下文工程、Agentic UX、MCP × A2A 协同、4 套行业落地蓝图），并在架构拓展模块补充 A2A 开放协议卡片。
- **v1.0**：发布学院风学习平台初版（4 阶段 9 讲、ReAct 模拟器、演练场与 API 接入、Workflow 编排、选型决策器与结业考核）。
