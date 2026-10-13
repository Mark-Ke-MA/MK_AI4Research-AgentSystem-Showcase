# 开发分工与工程范围

中文 | [English](../docs_en/CONTRIBUTIONS.md)

项目采用人机协作开发。Owner 定义需求、选择架构取舍、指导 AI 辅助实现、审阅行为、执行 owner 专属的部署和恢复操作，并从日常使用持续迭代。

AI 助手参与代码、测试、文档和诊断。源码是人机协作的系统成果，不表示全部由人类逐行手写。

| 能力 | 可核验证据 | 准确范围 |
| --- | --- | --- |
| Agent runtime 集成 | [架构](ARCHITECTURE.md)、Router 队列与历史、人格 runtime 分离 | 围绕上游 runtime 的自建基础设施 |
| 有状态故障处理 | [案例 1、2](ENGINEERING_CASES.md)、持久化不确定状态、中断语义 | 单机持久化与生命周期工程，不是分布式共识 |
| 数据生命周期 | Canonical L2 与派生索引、归档 generation、[Cleanup](../facilities/cleanup/README.md) | 明确覆盖边界内的合格可见文本保留与有界词法召回 |
| 权限与运维边界 | [权限](../facilities/permissions/README.md)、[Observer](../facilities/observer/README.md) | 共享登录主机上 owner 控制的能力边界 |
| 测试与诊断 | 合成测试、历史实际验收、分阶段发布、恢复案例 | 有范围和日期的验证，不虚构可靠性指标 |
| 资源协调 | 维护共享锁、有界状态与保留策略 | 本地协调，不等同于集群配额、伸缩或抢占 |
