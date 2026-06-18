# 4CRA：CityRL-Agent

本项目用于学习和展示：

**面向城市生活情境 Agent 的 LLM 工具调用策略强化学习**

项目目标不是做一个普通生活助手，而是把天气、交通、日历、节假日、本地活动和路线规划等工具组织成一个可评估的 LLM Agent 环境，并用 RL / contextual bandit 优化 Agent 的下一步动作选择。

## 技术定位

```text
LLM Agent
+ Tool Use
+ Contextual Decision Making
+ RL / Bandit Policy Optimization
```

LLM 负责：

- 理解用户请求；
- 生成任务计划；
- 整合工具返回的信息；
- 生成自然语言建议。

RL 策略层负责：

- 什么时候查天气；
- 什么时候查交通；
- 什么时候查日历和节假日；
- 什么时候查本地活动；
- 什么时候追问用户；
- 什么时候直接给出最终建议。

## 第一阶段目标

先做一个可控模拟环境，而不是直接接真实地图和新闻平台：

1. 构建城市情境任务集。
2. 实现 mock weather / traffic / calendar / event / route tools。
3. 实现 rule-based baseline agent。
4. 实现 contextual bandit 或 PPO 风格的工具调用策略。
5. 对比：
   - LLM-only baseline；
   - rule-based tool agent；
   - RL tool-use agent。

## 推荐入口

- [项目立项说明](docs/project/PROJECT_CHARTER_zh.md)
- [项目结构说明](docs/project/PROJECT_STRUCTURE_zh.md)
- [环境部署指南](docs/setup/ENVIRONMENT_zh.md)
- [依赖清单](docs/setup/PACKAGE_INVENTORY_zh.md)
- [论文索引](docs/references/paper_index.md)
- [中文阅读顺序](docs/references/reading_order_zh.md)

