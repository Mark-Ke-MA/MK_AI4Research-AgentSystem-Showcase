# 维护调度的相对关系

[English](../../../facilities_en/operations/schedules/REFERENCE.md) | 简体中文

这里展示协调原则，私人主机的时区、启动时刻及部署日期不公开。

| 设施 | 调度约束 | 协调机制 |
| --- | --- | --- |
| MQElite writer | 目标记忆日窗口结束后运行 | 非阻塞共享 fleet lock |
| Backup wrapper | 选择与其他维护任务错开的窗口 | 同一维护锁 |
| Cleanup | 为保护期后的候选安排周期扫描 | 同一维护锁 |

锁忙是跳过/阻断，不是执行成功。错峰减少通常的重叠，锁在任务超时时提供互斥。Runtime 任务独立继续；用户 LaunchAgent 不提供登录前的服务可用性保证。
