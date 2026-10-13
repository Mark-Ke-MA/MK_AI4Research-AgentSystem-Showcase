# CodeDocs

[English](../../../../../facilities_en/workspaces/CodexSpace/Private_Closure_Code/CodeDocs/README.md) | 简体中文

可露希尔维护的长期代码知识库。它不是源码镜像，也不是对话日志；它保存跨文件才能看清
的设计、科学意图、数据契约、来源边界和验证状态。

## 组织方式

CodeDocs 先按研究阶段分区，与 `Projects/` 对应：

```text
CodeDocs/
├── README.md
├── CodeDocs_Dashboard.base
└── example-stage/
    ├── architecture/
    ├── pipelines/
    ├── paper1/
    ├── paper2/
    ├── paper3/
    └── history/
```

未来的 `example-next-stage/`、补全的 `example-prior-stage/` 等应与 `example-stage/` 并列，而不是把不同
阶段的路径、依赖与科学假设混在同一套卡片中。

## 权威边界

- 当前行为：源码、配置和真实数据格式优先。
- 当前操作：项目旁 README 优先。
- 跨模块解释：active CodeDocs。
- 过去发生的事情：`history/`，只供追溯。

当 CodeDocs 与源码冲突时，不加兼容解释来糊住；应标记冲突并修正文档或另开代码任务。

## Metadata

active reference 使用：

```yaml
doc_role: canonical | guide | reference
status: active
science_basis: published-manuscript | submitted-manuscript | working-project | mixed
science_source: "short source identity"
science_reviewed_at: YYYY-MM-DD | null
static_verified_at: YYYY-MM-DD | null
runtime_verified_at: YYYY-MM-DD | null
science_verified_at: YYYY-MM-DD | null
verified_against:
  - Projects/...
code_paths:
  - Projects/...
```

`science_basis`、`science_source` 和 `science_reviewed_at` 只在文档承担科学解释时使用；
它们说明解释来自哪里、何时读过，不声称独立验证了论文结果。history 使用
`doc_role: history` 和 `status: historical`。空的 runtime/science verification 日期就是
没有验证，不能从 static review 或 source review 推导出来。

## 检索方式

先读研究阶段 README，再按 architecture、pipeline 或 Paper 进入。当前规模不需要单独
部署 RAG；保持 metadata、路径和职责干净后，未来无论全文检索还是 embedding index 都
可以机械生成，不反过来绑架文档结构。

`CodeDocs_Dashboard.base` 是可选的 Obsidian Bases 视图。即使没有 Obsidian，它也不
参与文档权威顺序。
