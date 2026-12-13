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
    <a href="https://fantoagi.github.io/agent-academy/labs/certification-quiz/">通关测验 & ADLC 清单</a>
     · 
    <a href="https://fantoagi.github.io/agent-academy/postmortems/01-production-postmortems/">生产故障解剖室</a>
  </p>
  <p>
    <img src="https://img.shields.io/badge/version-v3.2-0B0D12?style=flat-square" alt="Version" />
    <img src="https://img.shields.io/badge/Astro-Starlight-2563EB?style=flat-square" alt="Astro Starlight" />
    <img src="https://img.shields.io/badge/Lessons-27%20讲全深度-10B981?style=flat-square" alt="27 Lessons" />
    <a href="https://colab.research.google.com/github/fantoagi/agent-academy/blob/main/labs/Agent_Academy_P01_P04_Colab.ipynb">
      <img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab" />
    </a>
  </p>
</div>

---

## 为什么做这个平台？

市面上大多数 AI Agent 资料要么停留在“Prompt 合集与概念名词”，要么一上来就堆砌重型框架代码。**Agent 学院（v3.2）** 基于 **Astro Starlight** 构建，采用 **4A 双态视觉系统（黑曜石深色 × 瑞士纸感浅色）**，把 **27 讲全深度双轨教材、4A 矢量架构图、原生内嵌交互实验室、8 题通关测验与 ADLC 12 项验收清单、零配置 Colab/Python 实战与 5 大一线生产故障复盘** 整合进同一套学习闭环。

## 按你的目标选择起点

| 你的当前目标 | 推荐入口 | 核心覆盖 | 预期产出 |
| :--- | :--- | :--- | :--- |
| **厘清产品边界、UX 与 ROI** | [产品落地篇 · 第 1 讲](https://fantoagi.github.io/agent-academy/product/01-l1/) | 13 讲全厚度 PM 实战手册（五要素、Prompt、UX、ROI 与 4 大行业蓝图） | 可落地的 Agent PRD 与 ROI 测算模型 |
| **穿透框架，掌握底层工程可靠性** | [工程深潜篇 · EP01](https://fantoagi.github.io/agent-academy/engineering/01-ep01/) | 14 讲硬核机制 + 4 张 4A 矢量架构图 + 3 个内嵌交互实验室 | 独立定位生产故障与完成架构选型 |
| **7 天内写出可运行 Agent 作品** | [实战项目 · P01–P04](https://fantoagi.github.io/agent-academy/projects/01-minimal-agent-loop/) | 100 行原生 Loop → MCP 幂等 → 双时态记忆 → CI 评测门禁 + Colab 一键运行 | 1 个带自动化评测的 GitHub 作品仓库 |
| **通关自测与上线前硬核验收** | [通关测验 & ADLC 清单](https://fantoagi.github.io/agent-academy/labs/certification-quiz/) | 8 题即时判分通关测验 + 12 项可导出 Markdown 的上线核查表 | 一份可直接贴入 PR 的上线验收报告 |
| **避开一线生产事故深坑** | [生产故障解剖室](https://fantoagi.github.io/agent-academy/postmortems/01-production-postmortems/) | 账单暴涨 7.2 倍、语音打断错位、间接注入重复退款、RAG 权限穿透、多智能体死循环 | 生产级可观测与容灾 Checklist |

---

## 核心特色与架构升级（v3.2）

- **27 讲全自动学习进度闭环**：通过 Starlight `PageTitle` 全局组件覆写，全站 13 讲产品篇 + 14 讲工程篇 100% 覆盖本地打卡进度条，实时同步至首页双轨进度看板。
- **零断层的双轨内容深度**：产品落地篇 13 讲全部升级为决策矩阵 + PRD 验收清单级实战手册；工程深潜篇 14 讲内置 4 张 4A 矢量架构图（`EP01 / EP02 / EP07 / EP11`）与 3 个原生交互实验室（`EP08 / EP13 / EP14`）。
- **零配置动手实战**：提供 `labs/01`–`04` 零依赖 Python 源码与一键运行 [Google Colab Notebook](https://colab.research.google.com/github/fantoagi/agent-academy/blob/main/labs/Agent_Academy_P01_P04_Colab.ipynb)，无需 API Key 即可跑通核心机制。
- **独家生产故障解剖室**：5 个脱敏真实生产事故复盘（KV Cache 击穿、语音 Barge-in 游标错位、间接注入叠加无幂等、RAG 多租户权限穿透、Multi-Agent 乒乓死循环）。

## 本地开发与运行

```bash
npm install
npm run dev    # 本地开发预览
npm run build  # 构建静态站点（含 Pagefind 中文索引）
```

## 更新日志

- **v3.2**：通过 Starlight 组件覆写实现 **27 讲 100% 全局进度条覆盖**；补齐产品落地篇剩余 8 讲深度手册（消除全站内容断层）；新增 **4 张 4A 双态矢量架构图**（`EP01 / EP02 / EP07 / EP11`）、**8 题即时判分通关测验**、**可导出 Markdown 的 ADLC 12 项上线验收清单**；将「生产故障解剖室」扩充至 **5 大一线生产事故**。
- **v3.1**：上线原生 4A 交互实验室（`KvCacheLab` / `PassKLab` / `OwaspGuardrailLab`）、Colab 交互实验本、P02–P04 源码与生产故障解剖室初版。
- **v3.0**：全面重构为 Astro Starlight 平台架构与 4A 黑曜石/纸感浅色双态视觉系统。

## 关联生态

- **AI 资料聚合站**：[fantoagi/ai-learning-hub](https://github.com/fantoagi/ai-learning-hub)
- **创作者品牌**：**Agent范（`fantoAGI`）** — 从 Agent 到 AGI 的一线拆解与实战
