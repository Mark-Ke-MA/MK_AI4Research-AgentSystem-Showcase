# 备份设施

[English](../../facilities_en/backup/README.md) | 简体中文

摘录所依据的备份实现对人格源、runtime、Router、MQElite、owner policy、Cleanup 与工作区的指定根做**尽力而为的在线 tar 快照**，服务保持运行。它的保证弱于数据库一致性检查点。

新归档先写 partial，tar 成功后将旧 current 轮换为 previous，再将新归档提升为 current。排除 socket、缓存、临时文件与共享临时收件区；科研材料不按类型或大小一概丢弃，项目排除项使用明确相对路径。

计划/人工入口通过共享非阻塞维护锁协调 Cleanup 和 MQElite。它排除维护任务间的重叠，不阻止所有 runtime 写入。部署时可错开维护任务的启动窗口，具体时区与时刻不随本版发布。

`snapshot/` 保留两代归档的实体占位，没有归档字节。[POLICY](POLICY.md) 为规则改写。生产备份脚本未复制，因为其中的主机路径和真实数据复制操作对公开理解机制帮助有限。

历史记录验证初次归档、可读性、必要根和轮换；没有完成恢复演练、内容 checksum 或时点一致性证明。本版保留这些局限。
