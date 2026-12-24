# AI Daily Radar｜AI 早报

**中文** · [English](README.en.md)

每天用几分钟判断哪些 AI 动态值得继续追踪。默认在北京时间 **08:10** 生成一份中文早报。Follow Builders 提供建造者的原始观点、播客和官方博客，AIHOT 补充过去 24 小时的行业事件。两路分别核验，最后按事件和原始证据去重。

## 一份早报包含什么

- 一句话说清最重要的变化及其影响。
- 最多 3 条重点，带原始链接。保留互补观点和分歧，不重复转述同一公告。
- 可选的 Blog 候选速查。P0 重点最多 2 项，P1 备选最多 3 项，全篇统一编号。先查历史，只给建议。
- 一行说明数据时效、AIHOT 覆盖等级和缺口。一源失败，仍可阅读另一源的核实结果。

通常 500–700 字，含候选和覆盖最多 800 字（链接地址除外）。来源不足就缩短。

## 开始使用

| 用途 | 入口 | 调度建议（Asia/Shanghai） |
| --- | --- | --- |
| 默认合报 | [双源早报](prompts/combined-daily.zh-CN.md) | 每天 08:10 |
| 独立学习 | [每日认知拓展](prompts/daily-learning.zh-CN.md) | 自选，每天 08:30，一个原理与三道自测题 |
| 仅看建造者 | [Follow Builders](prompts/follow-builders-daily.zh-CN.md) | 单源备选，08:00 |
| 仅看行业动态 | [AIHOT](prompts/aihot-daily.zh-CN.md) | 单源备选，08:10 |

查看[上手步骤](docs/quickstart.md)和[调度示例](automations/chatgpt.yaml)。迁移时只留一个新闻调度，保留旧报历史供去重。学习任务按需启用，独立运行。仓库变更不会替你创建、修改或恢复任务。

## 核验和复用

Agent 读取 [AGENTS.md](AGENTS.md)、[任务清单](manifest.yaml) 和所选提示词。合报还要读取两份来源提示词及[上游约定](docs/source-contracts.md)。详见[工作方式](docs/architecture.md)。本项目不保管私人学习记录、运行标识、订阅状态或上游数据副本。

| 来源 | 更擅长 | 主要上游 | 完整性策略 |
|---|---|---|---|
| Follow Builders | builder 原始观点、播客、官方博客 | `zarazhangrui/follow-builders` | 检查 feed 新鲜度；播客连续两天为 0 时才触发原始源兜底 |
| AIHOT Daily | 更广的 24h AI 公开资讯池、热点、日报 | `aihot.news` REST/RSS/MCP/Skill | REST cursor 完整翻页才可判定 A；A 仅表示当前查询窗口的公开池完整，不代表 AIHOT 全库或全网资讯 |

## 与上游的关系

本仓库是**编排与审计层**，不是上游项目的 fork。

- Follow Builders 的代码、feed、source list 和原始 prompts 仍以上游 `zarazhangrui/follow-builders` 为准；本仓库只提供日报 wrapper 和额外的数据质量规则。
- AIHOT 的 API/Skill/MCP/RSS 合同以 `https://aihot.news/agent` 和其 OpenAPI 为准；本仓库不重新托管 AIHOT 内容。
- 上游发生实质变更时，执行任务应优先遵循最新上游合同，再保留本仓库明确声明的本地策略。

详见 [`THIRD_PARTY.md`](THIRD_PARTY.md) 和 [`docs/source-contracts.md`](docs/source-contracts.md)。

## 许可与沿革

原创文档、配置与提示词使用 [MIT License](LICENSE)。上游项目和内容遵循各自许可，见 [THIRD_PARTY.md](THIRD_PARTY.md)。[历史来源](docs/origin.md)记录最初的两份独立日报，[更新记录](CHANGELOG.md)说明版本差异。
