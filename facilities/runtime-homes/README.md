# 每个人格独立的 runtime home

[English](../../facilities_en/runtime-homes/README.md) | 简体中文

`homes/` 实体目录呈现各正式角色及独立测试 agent 的运行边界，保留指引、配置、会话、插件位置。它们是结构占位，不是 Codex 私人数据库结构的逐文件镜像，也不是可启动 home。

每个人格唯一 canonical app-server 服务原生客户端和消息适配器。独立 home 避免混淆认证、thread 状态、配置与人格上下文；同一 OS 账户下的不同目录不构成恶意用户隔离。

Codex 提供执行、原生持久化、工具和 Remote；本系统负责审核后的运行策略、服务配置和生命周期集成。用户偏好仅初始播种并持续保留，权限 override 由 Router release/owner policy 单独维护。这使权限刷新不覆盖 GUI 偏好。

目录不含真实认证、thread、socket 或 home 配置。相关说明见[权限](../permissions/README.md)与[运维](../operations/README.md)。
