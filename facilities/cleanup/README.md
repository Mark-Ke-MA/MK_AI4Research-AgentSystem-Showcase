# 按引用关系清理会话

[English](../../facilities_en/cleanup/README.md) | 简体中文

本目录保留原始纯规划模型与合成测试；生产 collector、持久化 adapter 和 thread 删除客户端未收录，因此这里的测试无法访问真实会话服务。

模型将内部子 agent 与父会话分组，记录首次观察的归档 marker，等待模型定义的保护期（此摘录为 72 小时），并沿保留引用传播保护。候选按引用拓扑排序，先删除引用者再处理祖先。执行前逐项复查；某组失败阻止其祖先，独立组仍可继续。

生产 adapter 另加 current-main、活动状态、历史身份和旧 main 的 MQElite 覆盖检查；远端操作前先保存 pending-delete，随后验证真实缺席。未解决结果继续保护。纯模型中 callback 返回成功，本身不构成持久化删除证据。

```sh
# 在此设施目录执行，仅使用纯模型测试。
python3 -B -m unittest discover -s tests -v
```

`state/` 是空结构位，没有 owner 账本。周期扫描与首次观察计时结合，意味着保护期结束后仍需等待下一次扫描；实际部署频率不在此披露。见[工程案例](../../docs/ENGINEERING_CASES.md)。
