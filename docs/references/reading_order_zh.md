# 推荐阅读顺序

目标不是按年份读，而是按 4CRA 的开发依赖读。

## Phase 1：先懂 LLM Agent 工具调用

1. ReAct
2. Toolformer
3. Gorilla
4. ToolLLM

读完应能回答：

- Agent loop 是什么；
- tool call 什么时候发生；
- API 选择和参数生成为什么难；
- ToolBench 这类数据怎么构造。

## Phase 2：建立评测意识

5. MetaTool
6. MINT
7. tau-bench
8. WebArena
9. TravelPlanner

读完应能回答：

- 什么叫 tool-use awareness；
- 为什么多轮交互比单轮问答难；
- 如何定义 task success；
- 为什么城市生活 Agent 更像 TravelPlanner / tau-bench，而不是普通 chatbot。

## Phase 3：理解 LLM+RL

10. InstructGPT
11. WebGPT
12. Hierarchical Multi-Turn RL
13. ReTool
14. Agent Lightning
15. Decision Transformer

读完应能回答：

- RLHF 和工具 Agent 训练有什么关系；
- delayed reward 如何用于多步 Agent；
- agent trajectory 如何拆成 RL transition；
- 为什么第一版可以先训练小 policy，而不是训练 LLM 本体。

## Phase 4：实现路线

最短实现路线：

```text
ReAct
-> MetaTool
-> TravelPlanner
-> tau-bench
-> Hierarchical Multi-Turn RL
-> ReTool / Agent Lightning
```

