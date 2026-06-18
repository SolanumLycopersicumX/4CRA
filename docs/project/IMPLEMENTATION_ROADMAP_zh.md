# 实施路线图

## Milestone 0：资料和骨架

状态：已启动。

- 建立 `/home/tomato/4CRA` 项目结构。
- 整理 LLM+RL / tool-use agent 论文。
- 下载论文 PDF 和提取文本。
- 建立最小 Python 包和测试。

## Milestone 1：模拟城市情境环境

目标：不接真实 API，先构造可控任务环境。

组件：

- mock weather tool；
- mock traffic tool；
- mock calendar / holiday tool；
- mock local event tool；
- mock route tool；
- user simulator；
- reward function。

核心指标：

- task success；
- missed critical information；
- unnecessary tool calls；
- clarification count；
- final recommendation score。

## Milestone 2：Agent Baselines

实现三种 baseline：

1. LLM-only：不调用工具，只根据用户输入回答。
2. Rule-based tool agent：按手写规则调用工具。
3. ReAct-style agent：reasoning/action/observation 循环。

## Milestone 3：RL / Bandit Tool Policy

先训练小 policy，不训练 LLM 本体。

动作空间：

- `call_weather`
- `call_traffic`
- `call_calendar`
- `call_holiday`
- `call_local_event`
- `call_route`
- `ask_clarification`
- `final_answer`

第一版算法：

- epsilon-greedy contextual bandit；
- UCB / Thompson sampling；
- 后续 PPO。

## Milestone 4：真实 API 适配

在模拟环境稳定后再接：

- 天气 API；
- 地图/路线 API；
- 节假日日历；
- 本地活动/新闻源；
- 用户日历。

真实 API 需要 `.env`，不能提交 key。

## Milestone 5：作品集展示

输出：

- README demo；
- 实验曲线；
- agent trace 可视化；
- 工具调用对比；
- 简历 bullet；
- 项目报告。

