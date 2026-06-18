# Paper Index

Last updated: 2026-06-18.

This index supports **CityRL-Agent: RL for tool-use policies in
context-aware LLM agents**.

## LLM Alignment and RL Foundations

| Priority | Paper | Link | Use in 4CRA |
|---:|---|---|---|
| 1 | Training language models to follow instructions with human feedback | https://arxiv.org/abs/2203.02155 | RLHF baseline and reward-model framing. |
| 1 | WebGPT: Browser-assisted question-answering with human feedback | https://arxiv.org/abs/2112.09332 | Tool-assisted browsing, references, behavior cloning, reward model. |
| 2 | Decision Transformer: Reinforcement Learning via Sequence Modeling | https://arxiv.org/abs/2106.01345 | Treating RL trajectories as sequences; useful for logged agent trajectories. |

## Tool-Use and Agent Foundations

| Priority | Paper | Link | Use in 4CRA |
|---:|---|---|---|
| 1 | ReAct: Synergizing Reasoning and Acting in Language Models | https://arxiv.org/abs/2210.03629 | Interleaved reasoning/action loop for tool agents. |
| 1 | Toolformer: Language Models Can Teach Themselves to Use Tools | https://arxiv.org/abs/2302.04761 | Deciding when and how to call tools. |
| 1 | Gorilla: Large Language Model Connected with Massive APIs | https://arxiv.org/abs/2305.15334 | API selection and argument generation with retrieval. |
| 1 | ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs | https://arxiv.org/abs/2307.16789 | ToolBench, API retrieval, tool-use training and evaluation. |
| 2 | A Survey on Large Language Model based Autonomous Agents | https://arxiv.org/abs/2308.11432 | Agent architecture map: planning, memory, action, evaluation. |
| 2 | The Rise and Potential of Large Language Model Based Agents | https://arxiv.org/abs/2309.07864 | Agent survey and terminology reference. |

## Tool-Use Evaluation and Planning Benchmarks

| Priority | Paper | Link | Use in 4CRA |
|---:|---|---|---|
| 1 | WebArena: A Realistic Web Environment for Building Autonomous Agents | https://arxiv.org/abs/2307.13854 | Realistic tool/web evaluation and task success metrics. |
| 1 | MINT: Evaluating LLMs in Multi-turn Interaction with Tools and Language Feedback | https://arxiv.org/abs/2309.10691 | Multi-turn tool use with language feedback. |
| 1 | MetaTool Benchmark for Large Language Models: Deciding Whether to Use Tools and Which to Use | https://arxiv.org/abs/2310.03128 | Tool-use awareness and tool selection. |
| 1 | TravelPlanner: A Benchmark for Real-World Planning with Language Agents | https://arxiv.org/abs/2402.01622 | Planning with constraints and tool data; closest to CityRL scenarios. |
| 1 | tau-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains | https://arxiv.org/abs/2406.12045 | Domain tools, user simulator, rule following, pass^k reliability. |

## RL for Multi-Turn / Tool-Using Agents

| Priority | Paper | Link | Use in 4CRA |
|---:|---|---|---|
| 1 | Training Language Model Agents via Hierarchical Multi-Turn RL | https://arxiv.org/abs/2402.19446 | Multi-turn RL formulation for LLM agents. |
| 1 | ReTool: Reinforcement Learning for Strategic Tool Use in LLMs | https://arxiv.org/abs/2504.11536 | RL for deciding when and how to invoke tools. |
| 1 | Agent Lightning: Train ANY AI Agents with Reinforcement Learning | https://arxiv.org/abs/2508.03680 | Decoupling agent execution from RL training; useful target architecture. |

