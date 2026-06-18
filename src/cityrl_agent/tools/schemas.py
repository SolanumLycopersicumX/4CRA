"""Typed schemas for city-life tools."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class ToolName(str, Enum):
    WEATHER = "weather"
    TRAFFIC = "traffic"
    CALENDAR = "calendar"
    HOLIDAY = "holiday"
    LOCAL_EVENT = "local_event"
    ROUTE = "route"


@dataclass(frozen=True)
class ToolCall:
    name: ToolName
    arguments: dict[str, str]


@dataclass(frozen=True)
class ToolResult:
    name: ToolName
    payload: dict[str, str | float | int | bool]
    is_relevant: bool = True

