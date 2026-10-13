# 运维、测试与恢复

[English](../../facilities_en/operations/README.md) | 简体中文

参考主机以 launchd 监督人格服务和计划维护。本目录实际存在的 `release-review/`、`validation/`、`recovery/`、`schedules/` 表达不同运行职责；内容是改写文档与结构位，不是已安装的服务配置。

`WORKFLOW.md` 说明从证据、实现到验收、恢复的过程。源码 checkout、构建制品和真实运行状态是不同对象。部分设施执行不可变版本制品，而小型 Cleanup 项目按其文档执行已审核工程源码；本版保留这个差异。

持久测试角色先在合成材料上提供集成证据，[测试工作区](../workspaces/CodexSpace/Private_ZOOT_Test/README.md) 与正式任务分离。本版发布的是离线摘录测试，历史 live acceptance 单独注明。

前端失联时先区分客户端/网络、认证、runtime 进程和 canonical thread。认证故障应先恢复认证并验证既有 runtime/main；新建替代会话本身不能解决认证问题。
