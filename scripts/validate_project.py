#!/usr/bin/env python3
"""Validate the 4CRA project scaffold."""

from __future__ import annotations

import csv
from pathlib import Path


REQUIRED_PATHS = [
    "README.md",
    "README_zh.md",
    "Codex_Log.md",
    "pyproject.toml",
    "requirements.txt",
    "requirements-dev.txt",
    "environment.yml",
    "docs/project/PROJECT_CHARTER_zh.md",
    "docs/project/PROJECT_STRUCTURE_zh.md",
    "docs/setup/ENVIRONMENT_zh.md",
    "docs/setup/PACKAGE_INVENTORY_zh.md",
    "docs/references/paper_index.md",
    "docs/references/reading_order_zh.md",
    "docs/references/external_repos.md",
    "src/cityrl_agent/__init__.py",
    "src/cityrl_agent/tools/schemas.py",
    "src/cityrl_agent/envs/city_context.py",
    "src/cityrl_agent/policies/bandit.py",
    "tests/test_scaffold.py",
]


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    missing = [path for path in REQUIRED_PATHS if not (root / path).exists()]
    if missing:
        print("Missing required paths:")
        for path in missing:
            print(f"- {path}")
        return 1

    paper_index = (root / "docs" / "references" / "paper_index.md").read_text(encoding="utf-8")
    arxiv_count = paper_index.count("https://arxiv.org/abs/")
    if arxiv_count < 15:
        print(f"Expected at least 15 arXiv links, found {arxiv_count}")
        return 1

    manifest = root / "docs" / "references" / "papers" / "papers_manifest.csv"
    if manifest.exists():
        with manifest.open("r", encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        if len(rows) != arxiv_count:
            print(f"Manifest rows ({len(rows)}) do not match arXiv links ({arxiv_count})")
            return 1

    print("4CRA scaffold validation passed.")
    print(f"Found {len(REQUIRED_PATHS)} required paths.")
    print(f"Found {arxiv_count} arXiv paper links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

