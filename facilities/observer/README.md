# 受限 SSH 观察入口

[English](../../facilities_en/observer/README.md) | 简体中文

参考实现采用 owner OS 账户下的专用受限 OpenSSH key 与 forced command，保留 owner 原有完整 SSH 入口。固定程序只提供 roots、list、read、status 等数据操作，解析带引号的 token 而不执行 shell 文本。

摘录实现按请求重新读取策略，使用目录描述符与 no-follow 逐级遍历，拒绝符号链接穿越和多硬链接文本读取，限定后缀、分块大小和目录扫描规模。排除规则跨根别名生效；分页不是文件系统一致性快照。

公开 `observer.py` 只将原私人 home/policy 路径改为本地合成 fixture 与空示例策略。空 roots 不开放文件；测试建立自己的临时根。`fixture-root/` 为合成 status 目标。没有 SSH 配置、密钥或安装脚本。

```sh
# 在此设施目录运行，不连接 SSH 或网络。
python3 -B -m unittest discover -s tests -v
```

受限沙盒可能阻断逐级打开父目录；测试环境要求与已知限制见[测试说明](../../docs/VERIFICATION.md)。

该方案限制一把 key 的协议，不限制同一 OS 登录下所有进程的能力。独立 agent 沙盒还须隔离 owner 的完整权限凭证与连接复用。程序测试也不等于整台 SSH 主机的安全验收。
