# 人格指引渲染与部署

[English](../../../facilities_en/persona-source/source/REFRESH_AGENTS.md) | 简体中文

`refresh_agents_md.py` 是人工触发的确定性发布工具。源文件、发布制品与运行环境中的采用分别验收；脚本负责文件生成与原子部署，服务和会话生命周期由所属流程管理。

## 输入模式

脚本显式注册支持的人格及其输入模式：

| 对象 | 模式 | canonical 输入 |
| --- | --- | --- |
| kaltsit、muelsyse、theresa、closure、amiya | composed | 根目录 USER.md、TEAM.md、ENVIRONMENT.md、RULES.md，加本人目录 SOUL.md |
| zoot | standalone | zoot/AGENTS.md |

组合模式按“对用户的认知、身份与人格、人格团队、所处环境、工作须知”排列。组件移除开头一级标题，内部标题降低一级，代码围栏内保持原样，换行统一为 LF。SOUL 承载身份、人格与表达，以及本人 STRUCTURE、WORKFLOW 的绝对路径；共享 RULES 承载通用行为规则。

独立模式由 `STANDALONE_SOURCES` 显式指定本人目录内的完整源文件，校验后逐字节复制，不拼装共享层、不调整标题或换行。输入缺失即报错。新 agent 的名称与模式须经审核后在脚本中注册。

两种模式均校验普通非符号链接文件、当前用户归属、非组/全局可写权限、非空 UTF-8、NUL、24 KiB 输出上限及现有退役框架标记。源摘要来自本次实际读取的数据。

## 运行方式

已安装位置的默认部署：

```bash
python3 ~/.codex-agents/refresh_agents_md.py --agent kaltsit
```

| 参数 | 行为 |
| --- | --- |
| `--dry-run` | 读取、渲染、校验；不创建锁或其他文件，不访问 runtime |
| `--compile-only` | 保存 release 与 compiled，不访问 runtime |
| `--check` | 只读比较源渲染结果、compiled 与 runtime；一致返回 0，不一致返回 1 |
| 无上述参数 | 保存 release、更新 compiled、备份未收录的旧 runtime 指引，原子替换 runtime AGENTS.md |
| `--homes-root /绝对路径` | 指定包含各 agent runtime 目录的父目录 |

输入或执行错误返回 2。部署要求目标 runtime 目录已经初始化；脚本不创建 CODEX_HOME。写入模式使用源根下的锁串行化。

正式安装的脚本默认使用 `~/.codex-homes/`。工作副本的部署与 `--check` 必须显式传入 `--homes-root`，从而使测试目标可见。隔离测试先在临时位置准备源副本和已初始化的测试 home，再使用该参数；不要将真实 runtime 作为隔离测试目标。

## 发布与追溯

- 修改 canonical 输入后先预览，再编译审阅，最后按授权部署；共享层修改影响所有组合模式人格，ZOOT 独立更新。
- `<agent>/releases/<release>/` 保留 AGENTS.md 与 manifest；`compiled/` 指向最近编译结果的文件副本。manifest 记录格式版本、输入模式、源摘要和产物摘要。
- 相同产物且来源记录一致时复用 release；来源记录变化会形成新 release。既有历史保留。
- 输出仅包含对象、状态、字节数、短摘要及 release 标识。正文从编译文件审阅。
- `--check` 证明磁盘内容一致；运行中的实际采用通过新回合或所属服务的验收流程确认。

本脚本与文档应同源更新。系统层的职责与操作入口见 Router 的 `docs/40-codex-agents/PERSONA_SOURCE_OF_TRUTH.md`。
