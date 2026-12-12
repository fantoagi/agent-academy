<div align="center">
  <img src="./public/brand/af-icon-dark.png" alt="Agent范 Logo" width="64" />
  <h1>Agent 学院 · AI Agent 一站式学习与工程实战平台</h1>
  <p><strong>从 Agent 到 AGI 的一线拆解与实战 · by Agent范（fantoAGI）</strong></p>
  <p>
    <a href="https://fantoagi.github.io/agent-academy/"><strong>在线访问学习站 ↗</strong></a>
     · 
    <a href="https://fantoagi.github.io/agent-academy/paths/choose-your-path/">按目标选路线</a>
     · 
    <a href="https://fantoagi.github.io/agent-academy/labs/kv-cache-and-passk/">交互实验室</a>
     · 
    <a href="https://fantoagi.github.io/agent-academy/projects/01-minimal-agent-loop/">实战项目阶梯</a>
  </p>
  <p>
    <img src="https://img.shields.io/badge/version-v3.0-0B0D12?style=flat-square" alt="Version" />
    <img src="https://img.shields.io/badge/Astro-Starlight-2563EB?style=flat-square" alt="Astro Starlight" />
    <img src="https://img.shields.io/badge/Lessons-27%20讲-10B981?style=flat-square" alt="27 Lessons" />
    <img src="https://img.shields.io/badge/Search-Pagefind%20中文检索-F59E0B?style=flat-square" alt="Pagefind" />
  </p>
</div>

---

## 为什么做这个平台？

市面上大多数 AI Agent 资料要么停留在“Prompt 合集与概念名词”，要么一上来就堆砌重型框架代码。**Agent 学院（v3.0）** 基于 **Astro Starlight** 构建，采用 **4A 双态视觉系统（黑曜石深色 × 瑞士纸感浅色）**，把 **产品架构、底层工程机制、交互式实验沙盒与可运行实战代码** 整合进同一套学习闭环。

## 按你的目标选择起点

| 你的当前目标 | 推荐入口 | 核心覆盖 | 预期产出 |
| :--- | :--- | :--- | :--- |
| **厘清产品边界、UX 与 ROI** | [产品落地篇 · 第 1 讲](https://fantoagi.github.io/agent-academy/product/01-l1/) | 五要素架构、Prompt、Agentic UX、成本与 PRD | 可落地的 Agent PRD 与 ROI 测算模型 |
| **穿透框架，掌握底层工程可靠性** | [工程深潜篇 · EP01](https://fantoagi.github.io/agent-academy/engineering/01-ep01/) | 错误复利、无状态循环、KV Cache、记忆、Evals | 独立定位生产故障与完成架构选型 |
| **7 天内写出可运行 Agent 作品** | [实战项目 · P01](https://fantoagi.github.io/agent-academy/projects/01-minimal-agent-loop/) | 100 行原生 Loop → MCP → 评测门禁 | 1 个带自动化评测的 GitHub 作品仓库 |

---

## 完整课程与功能体系

### 1. 产品落地篇（5 大阶段 · 共 13 讲）
面向产品经理与应用落地者，覆盖从 0 到 1 规划与验收 AI Agent 的完整方法论：
- **入门基石（第 1–2 讲）**：Chatbot / Workflow / Agent 边界、通用五要素架构
- **通用架构拆解（第 3–6 讲）**：产品级 System Prompt、ReAct/Plan-and-Execute/Reflection、工具调用与 RAG 分工、记忆与隐私边界
- **进阶与生产落地（第 7–8 讲）**：Multi-Agent 协作模式、Eval 评估与安全护栏
- **主流生态与高阶实战（第 9–13 讲）**：框架选型、上下文工程、Agentic UX、MCP × A2A 协同、4 套高频行业蓝图

### 2. 工程深潜篇（4 大模块 · 共 14 讲）
面向工程师与架构师，基于一手论文与官方工程文档拆解生产级 Agent 底层机制：
- **模块一（EP01–EP03）**：架构谱系与错误复利、100 行无状态循环与约束解码、Checkpoint 持久化与幂等防重
- **模块二（EP04–EP07）**：ACI 与 Agentic RAG、CodeAct 与微虚拟机沙盒、GUI Computer Use 与全双工语音、AAIF 协议栈（MCP / Skills / A2A）
- **模块三（EP08–EP11）**：上下文工程与 KV Cache 经济学、长运行 Harness、双时态记忆工程（Mem0 / Zep / Letta）、多智能体 Spawn-vs-Stay 权衡
- **模块四（EP12–EP14）**：RLVR 与变薄的脚手架、评测科学（`pass@k` vs `pass^k` 与裁判校准）、OpenTelemetry GenAI + OWASP Agentic Top 10 (2026) + ADLC 飞轮

### 3. 交互实验室与实战项目阶梯
- **首页实时交互组件**：`Agent Runtime Loop` 步进终端追踪、`pass@k` vs `pass^k` 可靠度实时滑块实验室
- **完整交互工具箱**：保留并打通 ReAct 模拟器、ROI/Token 成本计算器、Prompt 注入攻防沙盒、Eval 对比台、Agent PRD 生成器、KV Cache 成本模拟器、OWASP 2026 四道防线与 ADLC 12 项上线清单
- **可运行实战代码（`labs/`）**：
  - `labs/01-minimal-agent-loop/main.py`：90 行零框架 Python Agent Runtime Loop，支持任意 OpenAI 兼容接口（OpenAI / DeepSeek / Qwen / OpenRouter）

---

## 目录结构

```text
agent-academy/
├── .github/workflows/deploy.yml      # GitHub Actions 自动构建与 Pages 发布
├── astro.config.mjs                  # Astro Starlight 配置（中文导航与 Pagefind 检索）
├── public/
│   ├── brand/                        # Agent范 4A 深浅双色透明标识资产
│   └── legacy/                       # 完整保留的交互实验室与产品工具箱
├── src/
│   ├── pages/index.astro             # 4A 双态 + Bento 工作台定制首页
│   ├── styles/theme-4a.css           # Obsidian 深色 / Swiss Paper 浅色 Design Tokens
│   └── content/docs/
│       ├── paths/                    # 目标导向学习路线指南
│       ├── product/                  # 产品落地篇（13 篇独立 Markdown）
│       ├── engineering/              # 工程深潜篇（14 篇独立 Markdown）
│       ├── labs/                     # 交互实验室说明与入口
│       └── projects/                 # Project Ladder 实战项目指南
└── labs/
    └── 01-minimal-agent-loop/        # P01 可运行零框架 Python 源码
```

## 本地开发与运行

```bash
# 安装依赖并启动本地开发服务器
npm install
npm run dev

# 构建静态站点（输出至 dist/，含 Pagefind 中文索引）
npm run build
```

运行 P01 零框架 Agent 示例：

```bash
cd labs/01-minimal-agent-loop
export OPENAI_API_KEY="sk-..."
export OPENAI_BASE_URL="https://api.openai.com/v1"
python main.py "帮我估算 DAU 5000、每用户 6 步 ReAct 的月度成本"
```

## 更新日志

- **v3.0**：全面重构为 **Astro Starlight** 平台架构；上线 **4A 黑曜石深色 / 瑞士纸感浅色** 双态系统与 Bento 首页；将 27 讲拆分为独立 URL 的「产品落地篇（13 讲）」与「工程深潜篇（14 讲）」并启用 Pagefind 中文全文检索；新增 `labs/01-minimal-agent-loop` 可运行源码与 GitHub Actions 自动部署。
- **v2.0**：新增 4 模块 14 讲深度工程课程、4 大交互式工程实验室与 ADLC 12 项上线清单。
- **v1.0–v1.2**：发布产品视角 13 讲入门课程、ReAct 模拟器与产品实用工具箱。

## 关联生态

- **AI 资料聚合站**：[fantoagi/ai-learning-hub](https://github.com/fantoagi/ai-learning-hub)
- **创作者品牌**：**Agent范（`fantoAGI`）** — 从 Agent 到 AGI 的一线拆解与实战
