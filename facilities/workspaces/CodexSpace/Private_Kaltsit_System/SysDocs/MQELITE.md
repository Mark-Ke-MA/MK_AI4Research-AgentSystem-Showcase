# MQElite：长期记忆与归档

中文 | [English](../../../../../facilities_en/workspaces/CodexSpace/Private_Kaltsit_System/SysDocs/MQELITE.md)

## 职责与关系

MQElite 承担人格长期记忆的归档、索引与召回。人格隔离和历史可追溯性是维护时需要保持的核心性质。

日常召回通过本人格的正式接口完成；系统维护沿工程文档进入。数据组织、处理策略与调度机制由该系统的 canonical 文档维护。

## canonical 入口

日常召回使用已安装的 `recall-mqelite-memory` Skill 与相应接口。

工程根：`~/.codex-mqelite/project/`。以下路径相对此根：

| 目的 | 入口 |
| --- | --- |
| 系统概况与进一步导航 | `README.md` |
| 已记录的状态与验证依据 | `docs/CURRENT_STATE.md` |
| 架构与数据处理机制 | `docs/architecture.md` |
| 运维与恢复 | `docs/operations.md` |
| 发布与生产布局 | `docs/deployment.md`、`docs/production-layout.md` |
| 人格接入 | `docs/NEW_PERSONA_ONBOARDING.md` |

## 维护原则

先确定任务影响的人格、数据范围和处理阶段，再依操作手册选择必要的检查与变更。共享组件的维护须同时评估其他使用者的影响。

召回与数据维护均保持授权的人格范围；验证兼顾处理结果和数据完整性。通用工作方法见 [WORKFLOW.md](../WORKFLOW.md)。
