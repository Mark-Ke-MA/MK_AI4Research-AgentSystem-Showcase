# 恢复判断——改写示例

[English](../../../facilities_en/operations/recovery/WORKFLOW.md) | 简体中文

先识别失败层，再决定是否替换持久状态。连接失败可能来自传输、认证、runtime readiness 或会话生命周期。保留证据并选择精确授权的恢复操作。

恢复后检查原身份/上下文和相关入口，记录恢复了什么、哪些未测试。源码版本或进程存在不能独立证明端到端行为。
