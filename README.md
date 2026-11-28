# Agent 学院 · AI Agent 从入门到精通（产品与应用视角）

一个面向产品经理与应用落地者的学院风 AI Agent 交互式学习平台。课程从通用技术架构出发（五要素、System Prompt、ReAct 规划、Tools 与 RAG、记忆、多智能体与安全护栏），再拓展至主流平台、代码框架与开放协议（Dify、扣子 Coze、LangGraph、CrewAI、AutoGen、OpenAI Agents SDK、MCP、A2A）。

## 核心功能
- **课程讲堂**：5 阶段 13 讲体系化课程（新增上下文工程、Agentic UX、MCP×A2A 协同协议与 4 套行业落地蓝图），含核心心法、对比矩阵、随堂小测与本地进度打卡。
- **ReAct 模拟器**：3 个业务场景的单步/自动步进推理演示，同步高亮五要素架构状态。
- **实战演练场 & Workflow 编排**：支持自定义 System Prompt、挂载工具与节点开关模拟；内置演示引擎，并支持在页面右上角配置任意 OpenAI 兼容 HTTPS 大模型接口进行在线实测。
- **架构拓展与选型决策器**：4 维度交互式选型器 + Chart.js 能力雷达图 + 主流生态官方对比卡片。
- **结业考核**：8 道实战题自动评分与自定义署名电子结业证书。

## 目录结构
```text
agent-academy/
├── index.html             # 主应用页面（纯前端，零构建依赖）
├── assets/
│   └── hero-banner.jpg    # 学院风主视觉插画
├── .gitignore
└── README.md
```

## 快速推送到 GitHub 并开启 GitHub Pages
1. 在 GitHub 新建一个空仓库（例如 `agent-academy`）。
2. 解压本压缩包后，在项目根目录执行：
```bash
git init
git add .
git commit -m "feat: initial release of Agent Academy"
git branch -M main
git remote add origin https://github.com/<你的用户名>/<你的仓库名>.git
git push -u origin main
```
3. 如需免费在线访问，进入仓库 **Settings → Pages**，在 **Build and deployment** 中选择 `Deploy from a branch`，分支选 `main`、目录选 `/ (root)`，保存后即可通过 `https://<你的用户名>.github.io/<你的仓库名>/` 访问。
