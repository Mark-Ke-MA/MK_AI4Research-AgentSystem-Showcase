# Private_Closure_Code

[English](../../../../facilities_en/workspaces/CodexSpace/Private_Closure_Code/README.md) | 简体中文

可露希尔与博士维护代码、工程文档和调试协作材料的私人工作区。

这里不是人格定义或 Codex runtime；正式科研代码位于 `Projects/`，长期工程知识位于
`CodeDocs/`，长文本交流通过顶层两个通道文件完成。

## 从哪里开始

1. 读 `STRUCTURE.md`，确认文件应放在哪里。
2. 读 `WORKFLOW.md`，确认本轮工作的权限、风险和验证要求。
3. 进入目标项目并读它的 README。
4. 需要跨文件背景、设计意图或历史决策时，再查 `CodeDocs/`。

以下合成项目名仅展示入口结构：

- `Projects/example-stage/README.md`
- `CodeDocs/README.md`
- `CodeDocs/example-stage/README.md`

## 长文本交流通道

- `USER2AGENT.md`：博士向可露希尔提供不适合塞进聊天框的长需求、材料或上下文。
- `AGENT2USER.md`：可露希尔向博士交付长分析、草稿或需要逐段审阅的内容。

两个文件是工作通道，不是废弃占位符，也不是知识库。只有博士明确要求使用通道时才
写入；写完后的清理、归档或覆盖方式由当次任务决定。

## 当前边界

- `Projects/example-stage/` 是迁移后的研究阶段代码快照，当前不包含 Git 历史。
- 大型科研数据、MCMC chains、日志和可再生成结果主要位于外部数据盘。
- 文档层静态重建不等于执行科研代码，也不代表运行或科学回归通过。
- 已知代码风险与验证状态见 `CodeDocs/example-stage/architecture/VerificationMatrix.md`。
