# AI Daily Radar｜AI 早报

**中文** · [English](README.en.md)

每天北京时间 **08:10** 生成一份中文早报。先查 Follow Builders 和 AIHOT，再用 AINews、Humans on AI、TLDR AI、TUJL、Pulsar 查漏。不同入口可能都在转述同一篇报道，关键判断要追到原件。

## 一份早报包含什么

- 一句话说清最重要的变化及其影响。
- 约 4–6 个方向，通常 10–20 条新闻，其中 2–3 条加星。原件就近链接，材料少时不凑数。
- 值得深读的 0–3 个变化，解释哪些证据可能改变决定。
- 可选的 Blog 候选速查。P0 最多 2 项、P1 最多 3 项，统一编号。每项给出收藏理由、相较历史的研究增量、反例和待查证据。
- 简报本期补源贡献、主源时效、AIHOT 覆盖等级与缺口。部分来源不可用时照常交付已核实的内容。

## 初选之后再看一遍

先固定初选，再对照[落选复查规则](policies/selection-review.zh-CN.md)重看未选和合并的材料。能改变决定的独立进展有机会补入，关键限制和反证写回原条。允许零补入。简报只留一行结果及缺口。[架构与流程图](docs/architecture.md)说明采集、核验、交付与复盘之间的关系。

## 开始使用

| 用途 | 入口 | 调度建议（Asia/Shanghai） |
| --- | --- | --- |
| 默认合报 | [多源早报](prompts/combined-daily.zh-CN.md) | 每天 08:10 |
| 独立学习 | [每日认知拓展](prompts/daily-learning.zh-CN.md) | 自选，每天 08:30，一个原理与三道自测题 |
| 仅看建造者 | [Follow Builders](prompts/follow-builders-daily.zh-CN.md) | 单源备选，08:00 |
| 仅看行业动态 | [AIHOT](prompts/aihot-daily.zh-CN.md) | 单源备选，08:10 |

查看[上手步骤](docs/quickstart.md)和[调度示例](automations/chatgpt.yaml)。迁移时只留一个新闻调度，保留旧报历史供去重。学习任务按需启用，独立运行。仓库变更不会替你创建、修改或恢复任务。

## 核验和复用

Agent 读取 [AGENTS.md](AGENTS.md)、[任务清单](manifest.yaml) 和所选提示词。合报还要读取两份来源提示词及[上游约定](docs/source-contracts.md)。[信源清单](sources/registry.yaml)给出入口和用途，[核验规则](policies/verification.zh-CN.md)处理重复、原件与漏报。按[复评办法](evaluations/source-review.zh-CN.md)每周跨领域抽查，试用满 30 天后再决定是否调整来源。用[回放案例](evaluations/replay.zh-CN.md)检查变更，详见[工作方式](docs/architecture.md)。本项目不保管私人学习记录、运行标识、订阅状态或上游数据副本。

| 来源 | 更擅长 | 主要上游 | 完整性策略 |
|---|---|---|---|
| Follow Builders | builder 原始观点、播客、官方博客 | `zarazhangrui/follow-builders` | 检查 feed 新鲜度；播客连续两天为 0 时才触发原始源兜底 |
| AIHOT | 更广的 24h AI 公开资讯池、热点、日报 | `aihot.news` REST/RSS/MCP/Skill | REST cursor 完整翻页才可判定 A；A 仅表示当前查询窗口的公开池完整，不代表 AIHOT 全库或全网资讯 |
| 补充来源 | 从不同选材视角找遗漏、事实差异与反证 | [归档入口](sources/registry.yaml) | 核实际出刊与正文，按原始证据去重，不能提高 AIHOT 评级 |

## 与上游的关系

本仓库是**编排与审计层**，不是上游项目的 fork。

- Follow Builders 的代码、feed、source list 和原始 prompts 仍以上游 `zarazhangrui/follow-builders` 为准；本仓库只提供日报 wrapper 和额外的数据质量规则。
- AIHOT 的 API/Skill/MCP/RSS 合同以 `https://aihot.news/agent` 和其 OpenAPI 为准；本仓库不重新托管 AIHOT 内容。
- 上游发生实质变更时，执行任务应优先遵循最新上游合同，再保留本仓库明确声明的本地策略。

详见 [`THIRD_PARTY.md`](THIRD_PARTY.md) 和 [`docs/source-contracts.md`](docs/source-contracts.md)。

## 许可与沿革

原创文档、配置与提示词使用 [MIT License](LICENSE)。上游项目和内容遵循各自许可，见 [THIRD_PARTY.md](THIRD_PARTY.md)。[历史来源](docs/origin.md)记录最初的两份独立日报，[更新记录](CHANGELOG.md)说明版本差异。
