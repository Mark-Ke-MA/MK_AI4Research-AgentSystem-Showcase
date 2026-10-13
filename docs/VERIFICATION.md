# 运行合成测试

中文 | [English](../docs_en/VERIFICATION.md)

本仓库包含 Cleanup 的纯规划模型与 Observer 的只读协议测试。使用 Python 3.10+ 和兼容 POSIX 的环境；测试自行建立临时材料，不连接真实会话、SSH 或模型服务。

## Cleanup

从仓库根目录执行：

```sh
(cd facilities/cleanup && python3 -B -m unittest discover -s tests -v)
```

测试检查保护期、引用关系、活动状态、删除次序和失败传播。所选 14 项测试已在 macOS / Python 3.14 环境通过；这里不包含真实会话删除客户端。

## Observer

从仓库根目录执行：

```sh
(cd facilities/observer && python3 -B -m unittest discover -s tests -v)
```

测试检查路径限制、只读操作与输入边界。Observer 使用目录描述符逐级打开祖先目录，受限制的沙盒可能在这一步返回 `Operation not permitted`。

现有受限环境下，14 项测试中的 7 项受此限制而报错；其余通过结果也不足以单独证明完整路径安全性。完整验证需要允许相应目录遍历的隔离环境，程序仍保留原有 no-follow 检查。

人格指引渲染工具用于说明另一项设施，其部署功能不在上述测试范围内。阅读其工作方式见[人格源](../facilities/persona-source/README.md)。
