# MQElite 设施

[English](../../facilities_en/mqelite/README.md) | 简体中文

MQElite 将持久化的 canonical-main 对话证据归档为严格的每日 L2 文档，将 canonical 热数据/活动冷归档与可重建 ingest/index 状态分离。词法检索和有界、按人格限定的 MCP 接口支持召回；历史内容是证据，不授予权限。

`layout/` 保留版本化 runtime、配置和人格数据的实体位置，没有真实消息、摘要密钥、索引或生产配置。空目录表示存储职责，不是已生成的记录。

Fleet writer 的启动时间、日边界与时区属于配置参数，任务应在目标窗口结束后运行。按日历处理夏令时，日窗口不恒等于 24 小时。组件代码中的默认参数与 DST 测试保留为算法示例，不用于说明私人主机当前设置。Codex 原生记忆属于独立机制。

精选实现与测试见 **MK_AI4Research-MQElite-Showcase**。早期 MemoquasarEterna 提供归档设计沿革，当前实现不依赖退役 runtime；前身的准确归属在组件仓库说明。
