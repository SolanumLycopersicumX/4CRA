# 4CRA: CityRL-Agent

CityRL-Agent：面向城市生活场景的 LLM 工具调用策略强化学习

CityRL-Agent is a research and portfolio project for:

**Reinforcement Learning for Tool-Use Policies in Context-Aware LLM Agents**

The project studies a city-life planning agent that can use weather, traffic,
calendar, holiday, local-event, and route-planning tools. The LLM handles
language understanding and response generation; the RL policy layer learns when
to call tools, when to ask clarification questions, and when to produce final
recommendations.

## Why This Project

This is an application-oriented **LLM + RL** project for internship preparation.
It is not pure recommendation and not just an LLM wrapper. The central technical
question is:

> Can a small RL policy improve tool-calling decisions and reduce missing
> critical information in multi-step LLM agents?

## First Milestone

Build a simulated urban planning environment:

- weather, traffic, calendar, holiday, local event, and route tools;
- LLM-style planner interface;
- rule-based baseline agent;
- contextual-bandit or PPO-style tool-use policy;
- evaluation on task success, missed critical information, unnecessary tool
  calls, and user satisfaction reward.

## Directory Layout

```text
4CRA/
├── configs/
├── data/
├── docs/
├── experiments/
├── notebooks/
├── scripts/
├── src/cityrl_agent/
├── tests/
├── assets/
└── external/
```

## Quick Checks

```bash
python3 scripts/validate_project.py
python3 -m pytest
python3 -m compileall scripts src tests
```
