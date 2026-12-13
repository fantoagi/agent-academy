<div align="center">
  <img src="./public/brand/af-icon-dark.png" alt="Agent范 Logo" width="64" />
  <h1>Agent 学院 · AI Agent 一站式学习与工程实战平台</h1>
  <p><strong>从 Agent 到 AGI 的一线拆解与实战 · by Agent范（fantoAGI）</strong></p>
  <p>
    <a href="https://fantoagi.github.io/agent-academy/"><strong>在线访问学习站 ↗</strong></a>
     · 
    <a href="https://fantoagi.github.io/agent-academy/paths/choose-your-path/">按目标选路线</a>
     · 
    <a href="https://fantoagi.github.io/agent-academy/labs/kv-cache-and-passk/">原生 4A 实验室</a>
     · 
    <a href="https://fantoagi.github.io/agent-academy/projects/01-minimal-agent-loop/">P01–P04 实战阶梯</a>
     · 
    <a href="https://fantoagi.github.io/agent-academy/postmortems/01-production-postmortems/">生产故障解剖室</a>
  </p>
  <p>
    <img src="https://img.shields.io/badge/version-v3.1-0B0D12?style=flat-square" alt="Version" />
    <img src="https://img.shields.io/badge/Astro-Starlight-2563EB?style=flat-square" alt="Astro Starlight" />
    <img src="https://img.shields.io/badge/Lessons-27%20讲-10B981?style=flat-square" alt="27 Lessons" />
    <a href="https://colab.research.google.com/github/fantoagi/agent-academy/blob/main/labs/Agent_Academy_P01_P04_Colab.ipynb">
      <img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab" />
    </a>
  </p>
</div>

---

## 为什么做这个平台？

市面上大多数 AI Agent 资料要么停留在“Prompt 合集与概念名词”，要么一上来就堆砌重型框架代码。**Agent 学院（v3.1）** 基于 **Astro Starlight** 构建，采用 **4A 双态视觉系统（黑曜石深色 × 瑞士纸感浅色）**，把 **产品架构、底层工程机制、原生内嵌交互实验室、零配置 Colab/Python 实战与真实生产故障复盘** 整合进同一套学习闭环。

## 按你的目标选择起点

| 你的当前目标 | 推荐入口 | 核心覆盖 | 预期产出 |
| :--- | :--- | :--- | :--- |
| **厘清产品边界、UX 与 ROI** | [产品落地篇 · 第 1 讲](https://fantoagi.github.io/agent-academy/product/01-l1/) | 五要素架构、Prompt、Agentic UX、成本与 PRD | 可落地的 Agent PRD 与 ROI 测算模型 |
| **穿透框架，掌握底层工程可靠性** | [工程深潜篇 · EP01](https://fantoagi.github.io/agent-academy/engineering/01-ep01/) | 错误复利、无状态循环、KV Cache、记忆、Evals | 独立定位生产故障与完成架构选型 |
| **7 天内写出可运行 Agent 作品** | [实战项目 · P01–P04](https://fantoagi.github.io/agent-academy/projects/01-minimal-agent-loop/) | 100 行原生 Loop → MCP 幂等 → 双时态记忆 → CI 评测门禁 | 1 个带自动化评测的 GitHub 作品仓库 |
| **避开一线生产事故深坑** | [生产故障解剖室](https://fantoagi.github.io/agent-academy/postmortems/01-production-postmortems/) | 账单暴涨 7.2 倍、语音打断错位、间接注入与重复退款 | 生产级可观测与容灾 Checklist |

---

## 完整课程与功能体系

### 1. 产品落地篇（5 大阶段 · 共 13 讲）
面向产品经理与应用落地者，覆盖从 0 到 1 规划与验收 AI Agent 的完整方法论：
- **入门基石（第 1–2 讲）**：Chatbot / Workflow / Agent 边界、通用五要素架构
- **通用架构拆解（第 3–6 讲）**：产品级 System Prompt、ReAct/Plan-and-Execute/Reflection 深度手册、工具调用与 RAG 分工、记忆与隐私边界
- **进阶与生产落地（第 7–8 讲）**：Multi-Agent 协作模式、Eval 评估体系、ROI 测算与四层护栏
- **主流生态与高阶实战（第 9–13 讲）**：框架选型、上下文工程与可见性 UX、Agentic UX 五大范式与 L0/L1/L2 审批分层、MCP × A2A 协同、4 套高频行业蓝图（含智能语音 IVR / 电商售后）

### 2. 工程深潜篇（4 大模块 · 共 14 讲）
面向工程师与架构师，基于一手论文与官方工程文档拆解生产级 Agent 底层机制，并在 `EP08`、`EP13`、`EP14` 正文直接内嵌原生 4A 交互实验室与本地学习进度条：
- **模块一（EP01–EP03）**：架构谱系与错误复利、100 行无状态循环与约束解码、Checkpoint 持久化与幂等防重
- **模块二（EP04–EP07）**：ACI 与 Agentic RAG、CodeAct 与微虚拟机沙盒、GUI Computer Use 与全双工语音、AAIF 协议栈（MCP / Skills / A2A）
- **模块三（EP08–EP11）**：上下文工程与 KV Cache 经济学（内嵌 `KvCacheLab`）、长运行 Harness、双时态记忆工程（Mem0 / Zep / Letta）、多智能体 Spawn-vs-Stay 权衡
- **模块四（EP12–EP14）**：RLVR 与变薄的脚手架、评测科学（内嵌 `PassKLab`）、OpenTelemetry GenAI + OWASP Agentic Top 10 (2026)（内嵌 `OwaspGuardrailLab`）+ ADLC 飞轮

### 3. 原生 4A 交互实验室、Colab 与实战项目阶梯（`labs/`）
- **4A 双态原生交互组件**：`KvCacheLab`、`PassKLab`、`OwaspGuardrailLab` 与 `LessonProgressBar`（全局 27 讲进度自动同步至首页双轨进度条）
- **零配置 Google Colab Notebook**：[`labs/Agent_Academy_P01_P04_Colab.ipynb`](https://colab.research.google.com/github/fantoagi/agent-academy/blob/main/labs/Agent_Academy_P01_P04_Colab.ipynb) — 无需 API Key，浏览器一键跑通 P02–P04 全部核心机制
- **4 套零依赖可运行实战代码（`labs/`）**：
  - `labs/01-minimal-agent-loop/`：P01 · 90 行零框架 Python Agent Runtime Loop（支持任意 OpenAI 兼容接口）
  - `labs/02-mcp-checkpoint-agent/`：P02 · JSON-RPC 2.0 Stdio MCP 服务端 + SQLite Checkpoint 断点恢复 + 幂等防重
  - `labs/03-context-memory-agent/`：P03 · 双时态记忆引擎 + Prefix KV Cache 命中率对比实测
  - `labs/04-evals-adlc-capstone/`：P04 · 10 条边界/注入黄金评测集 + `pass^5` 与 OWASP 100% 拦截 CI 发布门禁

### 4. 独家：生产故障解剖室（Post-mortems）
基于真实一线生产环境脱敏复盘的 3 个高频高危事故：[在线阅读](https://fantoagi.github.io/agent-academy/postmortems/01-production-postmortems/)
1. **事故 #01**：System Prompt 头部插入秒级时间戳，导致 Prefix KV Cache 击穿、月账单暴涨 7.2 倍
2. **事故 #02**：全双工语音外呼 Barge-in 打断后播放游标错位，引发上下句语义撕裂
3. **事故 #03**：工单间接 Prompt 注入叠加重试无幂等键，触发越权与重复退款

---

## 目录结构

```text
agent-academy/
├── .github/workflows/deploy.yml      # GitHub Actions 自动构建与 Pages 发布
├── astro.config.mjs                  # Astro Starlight 配置（中文导航与 Pagefind 检索）
├── public/
│   ├── brand/                        # Agent范 4A 深浅双色透明标识资产
│   └── legacy/                       # 保留的历史交互工具箱归档
├── src/
│   ├── components/labs/              # 原生 4A 双态交互组件（KV Cache / Pass^k / OWASP / 进度条）
│   ├── pages/index.astro             # 4A 双态 + Bento 工作台定制首页（同步本地学习进度）
│   ├── styles/theme-4a.css           # Obsidian 深色 / Swiss Paper 浅色 Design Tokens
│   └── content/docs/
│       ├── paths/                    # 目标导向学习路线指南
│       ├── product/                  # 产品落地篇（13 讲）
│       ├── engineering/              # 工程深潜篇（14 讲，含原生实验室直嵌）
│       ├── labs/                     # 原生 4A 交互实验室聚合页
│       ├── projects/                 # P01–P04 实战项目教程（含 Colab 入口）
│       └── postmortems/              # 生产故障解剖室（3 个一线事故复盘）
└── labs/
    ├── Agent_Academy_P01_P04_Colab.ipynb  # 零配置 Colab 交互实验本
    ├── 01-minimal-agent-loop/        # P01 零框架原生 Loop
    ├── 02-mcp-checkpoint-agent/      # P02 MCP + Checkpoint + 幂等
    ├── 03-context-memory-agent/      # P03 双时态记忆 + KV Cache
    └── 04-evals-adlc-capstone/       # P04 Evals + OWASP CI 门禁
```

## 本地开发与运行

```bash
# 安装依赖并启动本地开发服务器
npm install
npm run dev

# 构建静态站点（输出至 dist/，含 Pagefind 中文索引）
npm run build
```

## 更新日志

- **v3.1**：上线 **4A 双态原生交互实验室**（`KvCacheLab` / `PassKLab` / `OwaspGuardrailLab`）并直接嵌入 `EP08` / `EP13` / `EP14` 正文；新增 **27 讲统一本地学习进度条**并与首页 Bento 卡片实时联动；补齐 **P02–P04 零依赖源码** 与 **一键运行 Google Colab Notebook**；深度扩写产品落地篇 5 讲核心手册；新增独家 **生产故障解剖室（Post-mortems）** 专栏。
- **v3.0**：全面重构为 **Astro Starlight** 平台架构；上线 **4A 黑曜石深色 / 瑞士纸感浅色** 双态系统与 Bento 首页；将 27 讲拆分为独立 URL 并启用 Pagefind 中文全文检索；新增 `labs/01-minimal-agent-loop` 与 GitHub Actions 自动部署。
- **v2.0**：新增 4 模块 14 讲深度工程课程、4 大交互式工程实验室与 ADLC 12 项上线清单。
- **v1.0–v1.2**：发布产品视角 13 讲入门课程、ReAct 模拟器与产品实用工具箱。

## 关联生态

- **AI 资料聚合站**：[fantoagi/ai-learning-hub](https://github.com/fantoagi/ai-learning-hub)
- **创作者品牌**：**Agent范（`fantoAGI`）** — 从 Agent 到 AGI 的一线拆解与实战
