# 人格源——原文脱敏副本

[English](../../facilities_en/persona-source/README.md) | 简体中文

[source/](source/) 展示人格源的文件结构。共享 [USER](source/USER.md)、[TEAM](source/TEAM.md)、[ENVIRONMENT](source/ENVIRONMENT.md)、[RULES](source/RULES.md)，五个人格的 SOUL 和 ZOOT 独立 AGENTS 均以原文件为基础；除隐私脱敏及合成环境示例外，保留原文，不概括规则。

人格表达与原有旧表述保留。个人资料和账户路径使用占位值，设备角色采用明确合成的示例；这些名称和路径不代表可连接的真实设备。

[REFRESH_AGENTS.md](source/REFRESH_AGENTS.md) 与 [refresh_agents_md.py](source/refresh_agents_md.py) 说明并实现人工触发的渲染、编译和部署。它们属于被展示的设施，不是本仓库的安装步骤；运行部署功能会写入指定运行环境，阅读设计不需要执行脚本。

每个人格自己的目录内保留 `compiled/`、`releases/` 空结构位，用于说明源文件与生成指引的关系。工作区规则从[工作区设施](../workspaces/README.md)浏览。
