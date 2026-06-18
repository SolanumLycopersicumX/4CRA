#!/usr/bin/env python3
"""Generate first-pass paper notes for 4CRA."""

from __future__ import annotations

import csv
import re
from pathlib import Path


NOTES: dict[str, dict[str, str]] = {
    "2203.02155": {
        "category": "RLHF / alignment",
        "takeaway": "InstructGPT establishes the standard SFT -> reward model -> RLHF pipeline for aligning LLM behavior with user intent.",
        "reuse": "Use as the conceptual base for reward modeling and user-preference optimization, but do not train a full LLM in the first 4CRA milestone.",
    },
    "2112.09332": {
        "category": "Tool-assisted QA / RLHF",
        "takeaway": "WebGPT combines browsing actions, references, behavior cloning, and reward-model selection for long-form answers.",
        "reuse": "Use its browsing trajectory idea as an analogy for weather/traffic/calendar tool trajectories.",
    },
    "2106.01345": {
        "category": "RL as sequence modeling",
        "takeaway": "Decision Transformer frames RL as modeling trajectories conditioned on return.",
        "reuse": "Useful later if 4CRA stores agent trajectories and trains sequence models from high-reward traces.",
    },
    "2210.03629": {
        "category": "Reasoning + acting",
        "takeaway": "ReAct interleaves reasoning traces and tool/environment actions.",
        "reuse": "Use as the first baseline agent loop: observe, reason, act, observe again.",
    },
    "2302.04761": {
        "category": "Tool-use learning",
        "takeaway": "Toolformer studies when to call tools, what arguments to pass, and how to incorporate tool outputs.",
        "reuse": "Directly maps to 4CRA's tool-use policy question.",
    },
    "2305.15334": {
        "category": "API calling",
        "takeaway": "Gorilla focuses on accurate API calls and reducing hallucinated API usage through retrieval-aware training.",
        "reuse": "Use for tool schema design and API documentation retrieval.",
    },
    "2307.16789": {
        "category": "Tool-use dataset and evaluation",
        "takeaway": "ToolLLM/ToolBench provides a pipeline for real-world API collection, instruction generation, trajectory annotation, and evaluation.",
        "reuse": "Use as a reference for synthetic task generation and tool-call trajectory labels.",
    },
    "2308.11432": {
        "category": "Agent survey",
        "takeaway": "Surveys LLM-based autonomous agents and common architecture components.",
        "reuse": "Use for terminology: planning, memory, action, tool, evaluation.",
    },
    "2309.07864": {
        "category": "Agent survey",
        "takeaway": "Provides a broader framing of LLM agents and their application potential.",
        "reuse": "Use for literature background in project reports.",
    },
    "2307.13854": {
        "category": "Agent benchmark",
        "takeaway": "WebArena shows realistic long-horizon web tasks are hard and need functional success metrics.",
        "reuse": "Use its success-rate framing when building 4CRA city tasks.",
    },
    "2309.10691": {
        "category": "Multi-turn tool evaluation",
        "takeaway": "MINT evaluates multi-turn interactions with tools and language feedback.",
        "reuse": "Use for simulated user feedback and multi-turn evaluation design.",
    },
    "2310.03128": {
        "category": "Tool selection benchmark",
        "takeaway": "MetaTool focuses on whether and which tools LLMs should use.",
        "reuse": "Use directly for 4CRA's action space: call weather, traffic, calendar, events, route, ask user, answer.",
    },
    "2402.01622": {
        "category": "Planning benchmark",
        "takeaway": "TravelPlanner evaluates real-world planning with constraints and tool data.",
        "reuse": "Closest benchmark to CityRL-Agent; use for constraint satisfaction and tool orchestration design.",
    },
    "2406.12045": {
        "category": "Tool-agent-user benchmark",
        "takeaway": "tau-bench evaluates realistic domain tools, user interaction, rule following, and reliability over repeated trials.",
        "reuse": "Use pass^k and final-state comparison ideas in 4CRA evaluation.",
    },
    "2402.19446": {
        "category": "Multi-turn RL",
        "takeaway": "Formalizes multi-turn RL for language model agents with long horizons and delayed rewards.",
        "reuse": "Use as the main RL formulation reference for 4CRA.",
    },
    "2504.11536": {
        "category": "RL for tool use",
        "takeaway": "ReTool studies RL for strategic tool invocation in long-form reasoning.",
        "reuse": "Use as a direct reference for training when and how to call tools.",
    },
    "2508.03680": {
        "category": "Agent RL framework",
        "takeaway": "Agent Lightning decouples agent execution from RL training and decomposes agent trajectories into RL transitions.",
        "reuse": "Use as the target architecture pattern after 4CRA's first baseline is stable.",
    },
}


def slugify(text: str) -> str:
    return re.sub(r"[^a-zA-Z0-9]+", "_", text.lower()).strip("_")[:80]


def load_manifest(root: Path) -> list[dict[str, str]]:
    manifest = root / "docs" / "references" / "papers" / "papers_manifest.csv"
    with manifest.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def make_note(row: dict[str, str]) -> str:
    arxiv_id = row["arxiv_id"]
    note = NOTES[arxiv_id]
    text_file = Path(row["filename"]).with_suffix(".txt").name
    return f"""# {row["title"]}

## Metadata

- arXiv: [{arxiv_id}]({row["abs_url"]})
- PDF: [local PDF](../../references/papers/{row["filename"]})
- Extracted text: [local text](../extracted_text/{text_file})
- Category: {note["category"]}

## One-Sentence Takeaway

{note["takeaway"]}

## What To Reuse In 4CRA

{note["reuse"]}

## Reading Checklist

- Identify the agent state, action, and observation definitions.
- Identify where tool calls appear in the trajectory.
- Identify what reward or evaluation signal is used.
- Record how this paper informs CityRL-Agent's weather/traffic/calendar/event tool policy.
"""


def write_individual_notes(root: Path, rows: list[dict[str, str]]) -> None:
    output_dir = root / "docs" / "paper_notes" / "individual"
    output_dir.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Individual Paper Notes",
        "",
        "Generated first-pass notes for 4CRA.",
        "",
    ]
    for row in rows:
        path = output_dir / f"{row['arxiv_id']}_{slugify(row['title'])}.md"
        path.write_text(make_note(row), encoding="utf-8")
        lines.append(f"- [{row['title']}](../../{path.relative_to(root)})")
    lines.append("")
    (output_dir / "README.md").write_text("\n".join(lines), encoding="utf-8")


def write_integrated_review(root: Path) -> None:
    text = """# Integrated Literature Review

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
"""
    (root / "docs" / "paper_notes" / "integrated_literature_review.md").write_text(
        text, encoding="utf-8"
    )


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    rows = load_manifest(root)
    missing = [row["arxiv_id"] for row in rows if row["arxiv_id"] not in NOTES]
    if missing:
        raise KeyError(f"Missing note metadata for: {missing}")
    write_individual_notes(root, rows)
    write_integrated_review(root)
    print(f"Wrote {len(rows)} individual notes.")
    print("Wrote docs/paper_notes/integrated_literature_review.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

