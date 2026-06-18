"""Minimal city context state and reward helpers."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CityContext:
    weather_risk: float
    traffic_risk: float
    calendar_urgency: float
    event_risk: float
    user_tolerance_for_interruptions: float


def validate_context(context: CityContext) -> None:
    values = [
        context.weather_risk,
        context.traffic_risk,
        context.calendar_urgency,
        context.event_risk,
        context.user_tolerance_for_interruptions,
    ]
    if any(value < 0.0 or value > 1.0 for value in values):
        raise ValueError("All context scores must be in [0, 1].")


def critical_info_score(context: CityContext) -> float:
    validate_context(context)
    return max(context.weather_risk, context.traffic_risk, context.calendar_urgency, context.event_risk)

