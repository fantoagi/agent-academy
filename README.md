# Agent 学院（v3.0）· Agent范（fantoAGI）

> **从 Agent 到 AGI 的一线拆解与实战** — 基于 Astro Starlight 构建的一站式 AI Agent 产品与工程学习平台。

## 平台结构

- **产品落地篇（13 讲）**：从 Chatbot 到 Agent 的边界、五要素架构、System Prompt、Agentic UX、MCP × A2A 与行业落地蓝图。
- **工程深潜篇（14 讲）**：错误复利、100 行无状态循环、ACI 与 CodeAct、KV Cache 经济学、双时态记忆、`pass^k` 评测、OTel 观测与 OWASP 2026。
- **交互实验室与工具箱**：实时 `pass@k` vs `pass^k` 实验室、ReAct 模拟器、KV Cache 成本曲线、ROI/PRD 生成器与 ADLC 12 项上线清单。
- **实战项目阶梯（`labs/`）**：从零框架 `01-minimal-agent-loop/main.py` 到生产级评测闭环。
- **4A 双态视觉系统**：融合黑曜石深色（Obsidian）与瑞士纸感浅色（Swiss Paper），内置 Pagefind 中文全文检索。

## 本地开发与 GitHub Pages 部署

```bash
npm install
npm run dev      # 本地预览 http://localhost:4321/agent-academy/
npm run build    # 构建静态产物至 dist/
```

推送至 `main` 分支后，`.github/workflows/deploy.yml` 会自动构建并发布到 GitHub Pages（在仓库 **Settings → Pages → Build and deployment → Source** 选择 **GitHub Actions** 即可）。
