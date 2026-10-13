# ADS 书目客户端

中文 | [English](../../../../../../facilities_en/workspaces/CodexSpace/Private_Muelsyse_Research/Citations/ADS/README.md)

[ads.py](ads.py) 为 agent 提供论文身份检索与完整 BibTeX 导出。先按 [ReadSpec](../ReadSpec.md) 检查本地卡片；需要获取或更新书目时使用本工具，写回规则以 [WriteSpec](../WriteSpec.md) 为准。

## 调用

运行环境为 Python 3.10 或更新版本，仅使用标准库。以下命令相对于本目录；其他工作目录使用脚本的完整路径。参数中的大写标识替换为实际值。

```sh
python3 ads.py search --doi 'DOI'
python3 ads.py search --arxiv 'ARXIV_ID'
python3 ads.py search --bibcode 'BIBCODE'
python3 ads.py search --query 'ADS_QUERY' --limit 5
python3 ads.py export 'BIBCODE_1' 'BIBCODE_2'
```

- `search` 每次选择一种输入方式；`--query` 接受基于公开书目信息的 ADS 查询表达式。默认返回最多 5 个候选，可用 `--limit` 调整至 1–50。
- `--arxiv` 接受带或不带 `arXiv:` 前缀的编号，查询时去掉版本后缀；实际阅读版本另记于卡片。
- `export` 接受已确认的 bibcode，每次最多 50 个，重复输入合并。旧标识或预印本与期刊版本的关系先通过查询核对，导出使用目标记录的当前 bibcode。
- 请求默认超时 20 秒，可在子命令前用 `--timeout` 调整至 1–50 秒。每次调用发起一次业务请求，失败后的重试由任务决定。

凭据由客户端内部读取。公开示例使用 `/example/credentials/service-token`，这是合成路径，不指向私人设备的实际凭据。主 agent 与获派读卡任务的子 agent 使用同一入口；派发时提供本 README 路径和已授权的操作范围。

## 输出与接入

业务结果以 JSON 写入标准输出；操作错误以含 `code`、`message` 的 JSON 写入标准错误。参数错误由命令行解析器说明。

| 结果 | 判断与处理 |
| --- | --- |
| `status=ok`，退出码 `0` | 正常完成；查询零匹配也是正常结果 |
| `status=partial`，退出码 `2` | 导出部分成功；保留成功条目，按逐篇错误处理缺项 |
| `status=error`，退出码 `2` | 按错误原因处理，区分服务失败与文献缺失 |

查询返回匹配总数、实际返回数及候选的题名、作者、年份、标识、出版信息和 ADS 链接。根据这些信息确认身份与引用版本，存在实质歧义时继续核对。

导出结果的 `results` 包含逐篇状态、`bibcode`、`bibtex_key`、完整 `bibtex` 和 `ads_url`；批次字段 `source`、`retrieved_at`、`export_settings` 记录来源。JSON 解码后的 `bibtex` 保留 ADS 原文，包括换行和 LaTeX 转义。条目按 key 与请求 bibcode 对应；缺项单独报告，未知或重复 key 返回错误。

导出采用完整作者列表（`maxauthor=0`）、bibcode key（`keyformat=%R`）和输入顺序（`sort="no sort"`）；期刊格式沿用 ADS 默认。接口和格式依据见 [ADS 导出服务](https://github.com/adsabs/export_service#api)及[格式说明](https://adsabs.github.io/help/actions/export)。

写回卡片时：

1. 核对导出条目的论文身份、版本及共享书目字段。
2. 将完整 `bibtex` 放入卡片代码块，同步 `ads_bibcode`、`bibtex_key` 和相关元数据；代码块外记录来源、设置、获取日期及所选版本。
3. 按 WriteSpec 更新书目核验状态与维护日期，再用 `citations.py check` 检查结构。科学内容核验独立维护。

具体写作任务从卡片提取所需条目，并确定项目书目采用的版本与 key。

## 诊断与维护

按需使用 `python3 ads.py check` 检查凭据存在性、文件属性与权限；加 `--online` 才验证查询端点的实际认证。导出端点通过一次目标文献导出验证。

| 故障 | 处理 |
| --- | --- |
| 凭据缺失、格式或权限异常，认证失败（401） | 请博士通过交互终端的 `configure` 入口维护凭据 |
| 访问拒绝（403） | 核对 ADS 账户访问资格 |
| `network` | 核对当轮 CLI 联网权限与连接；该结果不能判断 token 是否有效 |
| 限流（429） | 参考返回的限额信息，稍后处理未完成项 |
| `missing_record`、`identity_mismatch` | 重新核对目标版本与当前 bibcode |
| 响应格式、HTTP 或重定向错误 | 核对服务状态与接口，再决定重试 |

凭据目录权限为 `0700`、文件为 `0600`，通过 Git 忽略规则排除；迁移或分享工具时单独处理凭据。账号认证机制见 [ADS 官方说明](https://github.com/adsabs/adsabs-dev-api#access)。

修改客户端后运行 `python3 -B test_ads.py` 做离线验证；涉及服务交互的变更，再验证实际查询与导出。
