# MK · AI4Research — 把 AI 助手组织成长期工作伙伴

中文 | [English](README_en.md)

长期使用 AI 时，问题不只有“这次回答得好不好”：科研、代码、求职和生活材料应该怎样分开？换了对话，怎样找回以前的记录？哪些文件可以让助手修改，出了故障又怎样恢复？

这个仓库展示一套围绕 **Codex CLI 的 app-server** 建立的个人助手系统：用规则明确角色分工，用工作区保存任务材料，再用自建设施处理消息、历史记录和日常维护。这里的“人格”指不同的职责、表达方式与工作边界，不是分别训练了不同模型。

仓库提供脱敏后的真实规则、实体目录结构、工程说明和少量可测试代码，供读者理解设计、借鉴组织方法。**这是工程展示，不是下载后即可启动的完整产品。**

## 只想看工作流与人格规则？从这里开始

无需先理解消息路由或记忆系统，可以直接按自己的兴趣阅读：

| 想解决的问题 | 直接入口 |
| --- | --- |
| 怎样规定助手的授权、核验和交接方式？ | [共享行为规则 RULES.md](facilities/persona-source/source/RULES.md) |
| 怎样给不同助手分工，并定义表达方式？ | [团队职责 TEAM.md](facilities/persona-source/source/TEAM.md)与[人格源目录](facilities/persona-source/README.md)，例如[一份 SOUL.md](facilities/persona-source/source/kaltsit/SOUL.md) |
| 怎样组织科研任务、论文和文献材料？ | [科研工作流 WORKFLOW.md](facilities/workspaces/CodexSpace/Private_Muelsyse_Research/WORKFLOW.md)与[目录职责 STRUCTURE.md](facilities/workspaces/CodexSpace/Private_Muelsyse_Research/STRUCTURE.md) |
| 怎样维护系统并完成变更交付？ | [系统工作流 WORKFLOW.md](facilities/workspaces/CodexSpace/Private_Kaltsit_System/WORKFLOW.md) |
| 想看其他职责的工作区？ | [工作区总入口](facilities/workspaces/README.md)，涵盖科研、代码、求职、生活与系统维护 |

本系统把共享规则与每个人格的 `SOUL.md` 组合成运行时读取的 **`AGENTS.md`**。想了解这种拆分方式，见[组合与部署说明](facilities/persona-source/source/REFRESH_AGENTS.md)；[测试助手的 AGENTS.md](facilities/persona-source/source/zoot/AGENTS.md)则是一份独立文件的例子。公开目录没有包含私人运行环境中的生成文件。

这些文档保留非敏感原文，私人实例已经脱敏；借鉴时需要按自己的任务和权限重新判断适用范围。

## 整套系统怎样工作

Codex CLI 的 app-server 是可由其他程序连接的助手后端。本项目通过它使用模型、工具、会话和沙盒能力；围绕它增加长期协作所需的组织与维护机制。

```mermaid
flowchart LR
    A[使用者] --> B[桌面或手机原生入口]
    A --> C[Telegram / 飞书消息入口]
    B --> E["Codex CLI app-server<br/>模型交互、工具与会话"]
    C --> D["自建 Router<br/>把消息送入指定会话"]
    D --> E
    F[人格规则与工作区约定] --> E
    E --> G["授权工作区<br/>保存任务材料"]
    E --> H["自建 MQElite<br/>保存并检索对话记录"]
    H -->|返回历史证据| E
```

这里的 Router 是消息路由组件，MQElite 是记录与检索组件。桌面和手机的原生入口直接连接后端，消息平台入口才经过 Router。备份、清理、权限管理与只读诊断支持这套系统持续维护，完整关系见[架构说明](docs/ARCHITECTURE.md)。

## 哪些是自建的，哪些依赖 Codex

| 层次 | 负责什么 | 换用其他助手后端时 |
| --- | --- | --- |
| **上游能力** | Codex CLI app-server 提供模型交互、工具执行、会话协议与沙盒能力 | 需要替代后端提供相应能力；本项目没有实现 Codex 本身 |
| **自建机制** | 人格与工作区治理、消息排队和状态记录、对话归档检索、备份及清理规则 | 组织方法与部分核心逻辑可以借鉴或适配 |
| **适配与集成** | 将 Codex 的会话、回合和通知接到自建机制上，并协调权限与运行方式 | 需要按新后端的接口和行为重新实现、验证 |

**可迁移的是思路和部分逻辑，不是已经封装好的通用产品。** 当前实现还有 Codex 协议与操作系统依赖；改变模型服务的地址，不等于已经完成后端迁移。

## 想进一步了解工程实现

- [设施目录](facilities/README.md)：逐项浏览人格源、工作区、运行环境、路由、记忆、权限、备份、清理、只读观察与运维。
- [三个工程案例](docs/ENGINEERING_CASES.md)：消息中断、会话更换和归档清理中的具体判断。
- [MK_AI4Research-Router-Showcase](https://github.com/Mark-Ke-MA/MK_AI4Research-Router-Showcase)：消息路由与长期会话管理的核心代码。
- [MK_AI4Research-MQElite-Showcase](https://github.com/Mark-Ke-MA/MK_AI4Research-MQElite-Showcase)：对话归档、检索与离线演示。

后两个是独立展示仓库；本仓库负责整体组织方式，无需先读它们才能理解规则文档。

## 阅读与运行

阅读规则和架构说明不需要安装环境。希望检查代码行为时，可运行 Cleanup 与 Observer 的合成测试，具体命令和环境限制见[测试说明](docs/VERIFICATION.md)。人格源中的部署脚本属于被展示设施，阅读设计无需执行它。

## 来源与公开范围

本版整理于 **2026-10-11**，面向个人长期使用的系统。项目由人类主导需求、架构取舍、审阅与验收，AI 辅助实现和整理；[贡献说明](docs/CONTRIBUTIONS.md)区分了这些职责。

规则文件来自实际使用的文档，敏感内容定点脱敏；目录中的空占位保留组织结构，私人任务材料和运行数据未收录。选材和阅读边界见[材料说明](docs/EVIDENCE.md)。本仓库没有新增整体复用许可，上游权利归各自权利人。
