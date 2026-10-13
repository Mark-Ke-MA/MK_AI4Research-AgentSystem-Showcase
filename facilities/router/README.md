# Router 设施

[English](../../facilities_en/router/README.md) | 简体中文

Router 将已认证的消息输入协调到人格 canonical runtime。自有元数据分别管理 alias/generation、输入去重、有序任务、outbox、活动状态、reconcile 和 main epoch-history。

`layout/` 的实体位置展示工程源码、不可变发布制品、运行状态与只读接口的分离，不包含真实数据库或 socket。原生 GUI/Remote 经上游能力连接 runtime，绕过自建消息桥输入队列。

源码与测试位于 **MK_AI4Research-Router-Showcase**。这里负责它在[整体架构](../../docs/ARCHITECTURE.md)中的位置，不复制端点绑定、媒体或私密配置。
