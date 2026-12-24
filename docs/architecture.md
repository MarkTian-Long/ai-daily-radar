# Architecture

## Two lanes, one radar

AI Daily Radar 不把所有来源混进同一个抓取任务，而是保留两个独立 lane。

### Lane A — Follow Builders

目标是高信号：追踪 builder 的原创帖子、播客和官方博客。主要风险不是“资讯太少”，而是 feed 新鲜度、跨日重复和中央抓取偶发漏项。因此额外加入：

- 每次运行先同步上游；
- feed freshness 检查；
- Podcast 连续两天为 0 才触发原始源兜底；
- 跨日报 episode 去重；
- 不把抓取异常写成“今天没人更新”。

### Lane B — AIHOT

目标是广覆盖：尽量建立过去 24 小时公开 AI 事件集合。主要风险是“局部可见被误认为全量”。因此加入：

- REST cursor 完整链；
- 网页真实 next-link fallback；
- Pass 2 连续性复核；
- A/B/C 覆盖等级（A 仅表示 queried public pool/window 的分页完整性）；
- Hot Topics / Story / Daily 作为编辑层和查漏层，而不是重复计数。

## 一次执行，分别核验

北京时间 08:10 在同一次运行中检查两路数据。AIHOT 的 08:00 日刊与滚动 24 小时事件窗口分别记录。旧刊不能冒充当日更新。独立核验完成后按事件、阶段和原始证据合并。任一来源缺失，标明影响后继续，不能借用另一来源的可用性抬高评级。

完整候选材料在内部比较。新闻按决策影响精选，研究问题从全部材料提炼。输出长度、候选分级和编号统一由[合报提示词](../prompts/combined-daily.zh-CN.md)负责。旧单源模式可以单独执行，不能和合报同时调度。

[学习任务](../prompts/daily-learning.zh-CN.md)可以独立使用，依赖可见的学习反馈和可核验资料，不把日报当作必需输入。
