# Private_Theresa_Career — 工作区地图

**中文** | [English](../../../../facilities_en/workspaces/CodexSpace/Private_Theresa_Career/STRUCTURE.md)

本文件定义稳定的信息归属；[WORKFLOW.md](WORKFLOW.md) 定义读取和维护协议。具体条目、子目录、版本和当前状态由所属目录维护。

## 顶层结构

```text
Private_Theresa_Career/
├── STRUCTURE.md
├── WORKFLOW.md
├── plan.md
├── USER2AGENT.md
├── AGENT2USER.md
├── Materials/
│   ├── Experiences/
│   ├── Research/
│   └── Phrasing/
├── Writings/
├── Jobs/
├── Website/
└── Life/
```

## 信息归属

| 位置 | 职责 |
|---|---|
| `plan.md` | 当前阶段、近期行动顺序、等待事项及影响安排的约束 |
| `USER2AGENT.md` / `AGENT2USER.md` | 单次交接，吸收后清理 |
| `Materials/Experiences/` | 博士身份、学业与事业经历、本人贡献、成果状态及依据 |
| `Materials/Research/` | 科学内容、研究脉络、证据边界与原始来源 |
| `Materials/Phrasing/` | 经历事实的下游表达，供填表与措辞复用 |
| `Writings/` | 可复用的通用文稿及对应输出 |
| `Jobs/` | 机会检索、判断、联系、申请协调、岗位专属文稿与提交记录 |
| `Website/` | 个人网站项目 |
| `Life/` | 职业主线以外的日常事务与私人项目 |

博士学业／事业画像的 canonical 信息在 Materials。认知恢复以 Experiences 为起点，科学问题再进入 Research；Phrasing 按表达任务调用。证明文件由博士保管，具体申请需要时按需提供。

Writings 与 Jobs 中的成篇材料由 Materials 派生。公开发布件和提交件保存各自的用途与版本关系。

## 局部入口

每个需要多文件协作的目录维护简短入口，说明当前内容、编辑位置和必要链接。入口只随其所属内容变化；根文件记录职责，不枚举子项目。

- Materials 的 Experiences、Research、Phrasing 各以 `0-INDEX.md` 为入口；经历时间线位于 `Experiences/0-TIMELINE.md`。
- Writings 在文稿目录内标明当前正文、输出和评阅状态。
- Jobs 按赛道组织；赛道入口定位策略、检索来源和机会索引，具体机会记录承载详情与申请材料。
- Website、Life 的内部组织由对应项目维护，仅在相关任务中读取。

## Jobs 内部协议

下列类别为公开展示使用的中性示例，不表示个人的求职方向或地域。

```text
Jobs/
├── References/             申请排期与推荐人协调
├── Category_A/             A：示例类别 A
├── Category_B/             B：示例类别 B
├── Category_C/             C：示例类别 C
└── Category_D/             D：示例类别 D
```

每条赛道采用以下文件职责：

| 文件 | 职责 |
|---|---|
| `tracker.md` | 机会短索引、优先级、状态摘要与详情入口 |
| `strategy.md` | 该赛道的筛选、联系与推进原则 |
| `sources.md` | 检索来源及最近扫描的范围、日期、结果 |
| `guide.md` | 有长期参考价值的岗位制度与术语，按需建立 |

需要独立维护的条目使用 `<类别>_P<优先级>-<行动批次>_<名称>/`。条目内部按以下职责组织，文件和子目录随实际内容建立：

```text
条目/
├── tracker.md             当前状态、要求、判断、下一步与关键事件
├── research.md            较长的机构／科研匹配分析，按需拆出
├── sources/               JD、官方模板及必要原始资料
├── writing/               此申请的专属文稿、素材与对应输出
└── submitted/<提交日期>/  当次实际提交文件与提交记录
```

`tracker.md` 是条目的入口，链接其余材料。机构可先作为条目维护；若出现多个实际申请，在机构内分别建申请子目录，沿用上述职责，共用机构背景。

这套结构定义可预测的读取和写入位置；新增条目、材料或局部字段只更新所属入口。

## 申请与推荐人协调

`Jobs/References/applications.xlsx` 是特蕾西娅维护的 canonical spreadsheet。

尚在观察的机会由对应 tracker 维护；进入申请队列后，排期、实际提交日期及推荐人协调状态集中到工作簿。机会 tracker 负责岗位要求、申请决定、整体进展和实质交流。

表头、工作表、共享格式与当前申请名单由工作簿及其局部说明维护。对外分享使用导出件；如以后更换 canonical 载体，明确转移维护入口。

## 结构扩展

新条目及子目录按上述职责就近归属，并更新局部入口。只有目录职责、信息所有权或跨层协议变化时，才修改 STRUCTURE 或 WORKFLOW。
