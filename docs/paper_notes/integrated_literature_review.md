# Integrated Literature Review

## Scope

This review covers the initial 17 papers downloaded for 4CRA. The purpose is to
turn the literature into an implementable CityRL-Agent roadmap.

## 1. Tool Use Is A Sequential Decision Problem

ReAct, Toolformer, Gorilla, and ToolLLM show that tool use is not just API
syntax. The agent must decide whether a tool is needed, which tool to call, what
arguments to pass, and how to use the returned observation. For 4CRA, this means
weather, traffic, calendar, holiday, event, route, clarification, and final
answer should be explicit actions in the environment.

## 2. Evaluation Must Measure Outcomes, Not Pretty Answers

WebArena, MINT, MetaTool, TravelPlanner, and tau-bench all point to the same
lesson: realistic agents need task success metrics and final-state checks. For
4CRA, success should include whether the recommendation avoids missed critical
information, satisfies user constraints, uses necessary tools, and avoids
excessive interruptions.

## 3. RL Belongs In The Agent Policy Layer First

InstructGPT and WebGPT motivate reward modeling and preference optimization.
Hierarchical multi-turn RL, ReTool, and Agent Lightning are closer to the 4CRA
goal: optimize multi-step agent behavior with delayed rewards. The first
project milestone should train a small policy over agent actions rather than a
full LLM.

## 4. Recommended 4CRA Milestones

1. Build a simulated city context environment.
2. Implement ReAct-style and rule-based tool baselines.
3. Add a contextual-bandit policy for next-action selection.
4. Add PPO-style optimization if the environment is stable.
5. Evaluate against LLM-only and rule-based baselines.

## Claim Boundary

At bootstrap, 4CRA can claim a literature-backed project plan and local paper
archive. It cannot yet claim improved agent performance until experiments under
`experiments/` support that.
