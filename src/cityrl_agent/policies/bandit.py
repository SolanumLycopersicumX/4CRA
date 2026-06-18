"""Small contextual-bandit helpers for the first 4CRA milestone."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BanditAction:
    name: str
    score: float


def select_highest_score(actions: list[BanditAction]) -> BanditAction:
    if not actions:
        raise ValueError("At least one action is required.")
    return max(actions, key=lambda action: action.score)

