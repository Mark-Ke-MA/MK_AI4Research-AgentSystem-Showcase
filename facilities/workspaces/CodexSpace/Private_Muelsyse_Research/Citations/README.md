# Citations

中文 | [English](../../../../../facilities_en/workspaces/CodexSpace/Private_Muelsyse_Research/Citations/README.md)

科研文献工作库，用于定位论文、判断其支持的论断，并提取准确的引用条目。每篇论文以一张可持续维护的 Markdown 卡片保存；卡片中的结论与证据位置相连，阅读范围与核验状态明确可见。

## 任务入口

| 任务 | 入口 |
| --- | --- |
| 找论文、为写作寻找证据、读取已有卡片 | [ReadSpec.md](ReadSpec.md) |
| 新增卡片、核验或修正内容、记录回读所得 | [WriteSpec.md](WriteSpec.md) |
| 创建卡片骨架 | [CARD_TEMPLATE.md](CARD_TEMPLATE.md)，字段含义以 WriteSpec 为准 |
| 配置 ADS、检索书目身份、获取 BibTeX | [ADS/README.md](ADS/README.md) |

按当前任务进入相应规范。需要持久更新时，在工作区已授权的范围内进入写入流程。

## 组织方式

- `papers/<首字母>/<paper_id>.md`：论文卡片，按一作姓氏或团体署名的拉丁化首字母归入 A–Z；所需目录随卡片建立。
- `ReadSpec.md`：读取与检索协议。
- `WriteSpec.md`：卡片 schema、维护协议与写入检查。
- `CARD_TEMPLATE.md`：schema 对应的填写骨架。
- `citations.py`：本地只读检索、分层读取和 BibTeX 提取工具；用法见 ReadSpec。
- `ADS/`：ADS 书目客户端、配置与使用说明；为卡片提供可核验的导出条目。

卡片是文献记录的维护依据。检索结果及工具生成的索引是其派生视图。具体项目的书目文件保存该项目采用的引用版本，由项目任务决定何时更新。

## 规范分工

字段、状态和内容更新规则集中维护于 WriteSpec；ReadSpec 负责如何据此完成读取任务；模板保持与 schema 一致。工作区上层规范通过本 README 进入文献库。
