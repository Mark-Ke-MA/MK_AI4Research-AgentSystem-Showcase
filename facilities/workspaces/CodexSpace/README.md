# CodexSpace

[English](../../../facilities_en/workspaces/CodexSpace/README.md) | 简体中文

`~/Desktop/CodexSpace/` 是四位人格开展工作、维护项目状态和创建工作产物的可变工作区。

它不是人格 source of truth，也不是 Codex runtime。人格源位于 `~/.codex-agents/`，各人格 runtime 位于 `~/.codex-homes/`。

## 顶层结构

```text
CodexSpace/
├── README.md
├── Public_Inbox/
├── Public_Tools/
├── Private_Kaltsit_System/
├── Private_Muelsyse_Research/
├── Private_Theresa_Career/
├── Private_Closure_Code/
└── Private_ZOOT_Test/
```

## 公共区域

- `Public_Inbox/`：归属尚不明确、需要跨人格临时传递或等待整理的材料。它是暂存区，不是长期知识库、记忆系统或 canonical 文档区。
- `Public_Tools/`：稳定、可复用且确有跨人格使用价值的工具。每个工具以自身 README 说明入口、依赖和安全边界。

公共区域不等于任意写入。正式产物一旦归属明确，应进入对应私人工作区或项目。

## 私人工作区

- `Private_Kaltsit_System/`：凯尔希的系统协调、基础设施和系统项目。
- `Private_Muelsyse_Research/`：缪尔赛思的科研、文献、知识库和学术写作。
- `Private_Theresa_Career/`：特蕾西娅的职业发展、申请材料和相关规划。
- `Private_Closure_Code/`：可露希尔的代码项目、工程文档和调试协作。

私人工作区默认互相隔离。其他人格不应读取或写入不属于自己的私人工作区，除非用户针对具体任务明确授权。

正式工作开始前，应读取对应私人工作区内的 `STRUCTURE.md` 与 `WORKFLOW.md`。具体项目知识以项目自己的 README、文档和代码事实为准。

## 测试基础设施

- `Private_ZOOT_Test/`：ZOOT 的持久测试沙盒。ZOOT 是专用集成测试 agent，不是第五位长期人格。该目录及其 `README.md` 长期保留，其他内容默认为可丢弃测试产物；具体边界以目录内 README 为准。

## 放置与治理原则

- 人格定义、runtime 状态和工作材料不得互相混放。
- 未成熟想法优先留在对话或人格自身的记忆机制中；形成正式工作后再写入对应工作区。
- 公共规则直接写入顶层 README 或相关工具文档，不另设重复的公共规范层。
- `CodexSpace/` 根目录不作为单一 Git 仓库；需要版本控制的项目在项目目录内独立维护。
