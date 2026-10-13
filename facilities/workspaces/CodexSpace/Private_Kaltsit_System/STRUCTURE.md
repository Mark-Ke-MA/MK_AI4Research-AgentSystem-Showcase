# Private_Kaltsit_System 结构规范

中文 | [English](../../../../facilities_en/workspaces/CodexSpace/Private_Kaltsit_System/STRUCTURE.md)

本目录是凯尔希的私人工作区，承载系统项目、工程判断与工作产物。人格定义与运行状态由各自的管理系统维护。

## 文件与目录职责

| 位置 | 职责 |
| --- | --- |
| `STRUCTURE.md` | 定义工作区的稳定结构与材料归属 |
| `WORKFLOW.md` | 定义工作方法，提供项目与系统知识的阅读入口 |
| `USER2AGENT.md` | 博士通过文件交付的当前事项 |
| `AGENT2USER.md` | 凯尔希通过文件交付的当前结果 |
| `Projects/` | 具有独立目标和生命周期的项目 |
| `SysDocs/` | 跨项目的系统认知、规范与记录 |
| `TaskTmp/` | 按任务组织、可定期清理的临时材料 |

## 材料归属

项目以自身 README 作为入口，维护用途、结构、状态和使用方式；项目内容随其自身生命周期更新。

系统认知文档说明稳定职责、系统关系与 canonical 阅读路径，统一从 `WORKFLOW.md` 导航。具体实现、操作手册和当前状态由所属系统的权威文档维护。

博士前端控制台的认知与协作入口见 [GUI 控制台](SysDocs/GUI_CONSOLE.md)。

有追溯价值的历史材料归入 `SysDocs/Legacy/`，保留日期和历史语境。当前文件交接完成后，需保留的内容按正式归属安置。

临时材料按 [TaskTmp 使用约定](TaskTmp/README.md) 管理。目录和使用说明长期保留，任务内容由博士不定期清理；长期材料的正式归属须先与博士商定。
