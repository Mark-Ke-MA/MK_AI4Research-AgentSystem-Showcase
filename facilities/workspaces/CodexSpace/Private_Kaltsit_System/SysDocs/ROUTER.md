# Router：路由与服务维护

中文 | [English](../../../../../facilities_en/workspaces/CodexSpace/Private_Kaltsit_System/SysDocs/ROUTER.md)

## 职责与关系

Router 承担人格运行环境与交互入口之间的路由协调，并管理会话连续性和相关服务的生命周期。

维护时区分工程源码、发布制品与实际运行状态。它们各自的管理方式及相互转换流程，由 Router 的 canonical 文档维护。

## canonical 入口

工程根：`~/.codex-router/project/`。以下路径相对此根：

| 目的 | 入口 |
| --- | --- |
| 系统概况与进一步导航 | `README.md`、`docs/README.md` |
| 已记录的状态与验证依据 | `docs/00-governance/CURRENT_STATE.md` |
| 使用方式与 owner 操作 | `OWNER_AND_AGENT_GUIDE.md` |
| 服务维护与恢复 | `docs/60-operations/SERVICE_LIFECYCLE.md` |
| 开发与发布 | `docs/60-operations/DEVELOPMENT_AND_RELEASE.md` |

## 维护原则

从任务相关文档和必要的只读观察定位问题。变更依照当前操作手册处理工作连续性、服务依赖、生效验证与恢复。

main 生命周期操作由博士通过 owner 入口控制。其他操作依任务授权执行，通用工作方法见 [WORKFLOW.md](../WORKFLOW.md)。
