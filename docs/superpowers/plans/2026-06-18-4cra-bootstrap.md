# 4CRA Bootstrap Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Bootstrap `/home/tomato/4CRA` as a maintainable CityRL-Agent research project.

**Architecture:** The project uses a Python package under `src/cityrl_agent`, docs-first research management under `docs/`, and reproducible scripts under `scripts/`. The first implementation target is a simulated city context environment with explicit tool actions and reward signals.

**Tech Stack:** Python 3.11, NumPy, Pydantic, PyYAML, pytest, arXiv PDFs, pdftotext.

---

### Task 1: Project Scaffold

**Files:**
- Create: `README.md`
- Create: `README_zh.md`
- Create: `.gitignore`
- Create: `pyproject.toml`
- Create: `environment.yml`
- Create: `requirements.txt`
- Create: `requirements-dev.txt`

- [x] Create numbered project folder `/home/tomato/4CRA`.
- [x] Add bilingual README and environment files.
- [x] Add Python packaging metadata.

### Task 2: Research Documentation

**Files:**
- Create: `docs/project/PROJECT_CHARTER_zh.md`
- Create: `docs/project/PROJECT_STRUCTURE_zh.md`
- Create: `docs/project/IMPLEMENTATION_ROADMAP_zh.md`
- Create: `docs/references/paper_index.md`
- Create: `docs/references/reading_order_zh.md`
- Create: `docs/references/tool_api_inventory_zh.md`

- [x] Define CityRL-Agent as LLM Agent + Tool Use + RL policy optimization.
- [x] Document project boundaries and milestones.
- [x] Collect core papers and reading order.

### Task 3: Paper Archive

**Files:**
- Create: `scripts/download_papers.py`
- Create: `scripts/extract_paper_text.py`
- Create: `scripts/generate_paper_notes.py`
- Generate: `docs/references/papers/papers_manifest.csv`
- Generate: `docs/paper_notes/extracted_text/text_manifest.csv`
- Generate: `docs/paper_notes/individual/*.md`

- [x] Download arXiv PDFs.
- [x] Extract text with `pdftotext`.
- [x] Generate first-pass notes and integrated review.

### Task 4: Minimal Code Skeleton

**Files:**
- Create: `src/cityrl_agent/tools/schemas.py`
- Create: `src/cityrl_agent/envs/city_context.py`
- Create: `src/cityrl_agent/policies/bandit.py`
- Create: `tests/test_scaffold.py`

- [x] Add typed tool-call schemas.
- [x] Add city context score helper.
- [x] Add simple bandit action selector.
- [x] Add scaffold tests.

### Task 5: Verification

**Commands:**

```bash
python3 scripts/validate_project.py
PYTHONPATH=src python3 -m pytest
python3 -m compileall scripts src tests
```

- [x] Run scaffold validation.
- [x] Run tests.
- [x] Run compileall.
