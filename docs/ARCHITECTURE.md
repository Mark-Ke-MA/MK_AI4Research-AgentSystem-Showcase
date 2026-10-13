# 架构与职责

中文 | [English](../docs_en/ARCHITECTURE.md)

## 三类不同的状态

| 层 | 权威来源 | 变化方式与生命周期 |
| --- | --- | --- |
| 人格源 | 审核后的共享规则与角色源 | 经人工审核、编译与部署；不等同于聊天历史 |
| Runtime | 每个人格的 Codex home 与 app-server | 上游提供认证、会话、工具执行与原生状态 |
| 工作区 | CodexSpace 内有明确角色归属的材料 | 高频任务产物与项目更新 |

Router 管理消息交付与会话控制元数据；MQElite 管理 canonical 归档和可重建的召回状态。它们都不替代 runtime 或人格定义。

```mermaid
flowchart LR
    Human[使用者] --> Desktop[原生桌面端 / 手机 Remote]
    Human --> Bridges[Telegram / 飞书]
    Desktop --> Runtime[每个人格唯一的 Codex app-server]
    Bridges --> Router[自建 Router：认证、持久化、排队]
    Router --> Runtime
    Runtime --> Tools[上游工具执行与沙盒]
    Tools --> Workspace[授权工作区]
    Runtime --> Model[外部模型服务]
    Source[审核的人格源] --> Instructions[渲染后的指引]
    Instructions --> Runtime
    Router --> Epochs[只读 main epoch 历史]
    Epochs --> Writer[MQElite writer]
    Runtime -->|已持久化 turns| Writer
    Writer --> Archive[Canonical L2 / 冷归档]
    Archive --> Index[可重建词法索引]
    Index --> Recall[人格限定的 MCP recall]
    Recall --> Runtime
```

原生 Remote 通过上游能力连接既有 runtime，输入不经过自建的消息桥队列。Router 观察运行活动并按已有策略协调，因此不声称所有入口构成统一事务。GUI 与消息平台的可见聊天历史可以不同，即使它们指向同一 protected main。

## 一次输入的两条路线

消息桥先认证端点、规范化内容，再写入 Router 持久化队列。Router 解析 protected main，与 runtime 活动协调，启动具有精确关联的 turn；结果进入 outbox，再交付平台。执行状态与交付状态分别保存。外部效果不明确时需要 reconcile，持久化本身并不提供跨平台端到端 exactly-once 保证。

原生 GUI/Remote 由 Codex 直接提供会话选择、fork、流式输出和工具执行。Router 的 canonical alias 保证消息桥始终路由到 protected main。Main rotation 是独立 owner 操作，需要静止条件检查并记录 epoch；创建新 GUI 任务不会隐式轮换 main。

Runtime 使用已部署的人格指引，在当前权限档位内执行工具，产物进入允许的工作区。MQElite 随后结合 main-history 时间区间读取已持久化的合格对话证据。Recall 返回有界的历史证据，不自动语义改写历史。

## 自建部分与上游边界

| 本系统实现或集成 | 外部系统提供 |
| --- | --- |
| Router 适配/控制层、队列/outbox、guardian、epoch-history 接口 | Codex app-server、Remote 前端与会话/工具协议 |
| 人格源组合、部署流程、工作区规则与交接方式 | 模型推理与上游 agent 执行循环 |
| 权限模板、目录校验和 owner 操作流程 | Codex 沙盒、macOS 与文件系统执行权限 |
| MQElite 提取/reconcile、L2 归档、词法索引与召回接口 | SQLite/FTS5 与 runtime 持久化的 source turns |
| Cleanup 引用图和记忆覆盖检查、备份协调、Observer 协议 | launchd、tar、OpenSSH、Tailscale 传输 |

参考部署中的人格共享同一 OS 登录账户。这些是有实际作用的策略与数据边界，但不是针对恶意租户的 OS 隔离。系统服务于个人长期工作，不是多租户平台。

## 规模与依赖

参考系统包含五个正式角色和一个独立合成测试 agent，运行于常驻 macOS 主机，笔记本和手机作为客户端。网络与模型认证仍是外部依赖。笔记本独立助手及 Observer 提供另一条诊断路线，但无法保证在主机断电或网络失效时恢复服务。

上述机器角色与连接关系用于说明参考架构，不提供私人设备标识或现网部署清单。公开材料描述设计，不提供当前部署健康结论。
