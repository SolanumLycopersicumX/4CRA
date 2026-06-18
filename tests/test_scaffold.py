from pathlib import Path

import pytest

from cityrl_agent.envs.city_context import CityContext, critical_info_score
from cityrl_agent.policies.bandit import BanditAction, select_highest_score
from cityrl_agent.tools.schemas import ToolCall, ToolName


def test_required_project_files_exist() -> None:
    root = Path(__file__).resolve().parents[1]
    required = [
        root / "README.md",
        root / "README_zh.md",
        root / "docs" / "project" / "PROJECT_CHARTER_zh.md",
        root / "docs" / "references" / "paper_index.md",
        root / "docs" / "references" / "reading_order_zh.md",
        root / "scripts" / "download_papers.py",
        root / "src" / "cityrl_agent" / "tools" / "schemas.py",
    ]
    assert all(path.exists() for path in required)


def test_paper_index_has_agent_and_rl_papers() -> None:
    root = Path(__file__).resolve().parents[1]
    text = (root / "docs" / "references" / "paper_index.md").read_text(encoding="utf-8")
    assert text.count("https://arxiv.org/abs/") >= 15
    assert "ReAct" in text
    assert "Toolformer" in text
    assert "Agent Lightning" in text


def test_tool_schema_accepts_weather_call() -> None:
    call = ToolCall(name=ToolName.WEATHER, arguments={"city": "Shanghai"})
    assert call.name == ToolName.WEATHER
    assert call.arguments["city"] == "Shanghai"


def test_city_context_score_validates_ranges() -> None:
    context = CityContext(
        weather_risk=0.2,
        traffic_risk=0.8,
        calendar_urgency=0.5,
        event_risk=0.3,
        user_tolerance_for_interruptions=0.6,
    )
    assert critical_info_score(context) == 0.8
    with pytest.raises(ValueError):
        critical_info_score(
            CityContext(
                weather_risk=1.2,
                traffic_risk=0.1,
                calendar_urgency=0.1,
                event_risk=0.1,
                user_tolerance_for_interruptions=0.1,
            )
        )


def test_bandit_selects_highest_score() -> None:
    action = select_highest_score(
        [
            BanditAction("call_weather", 0.2),
            BanditAction("call_traffic", 0.9),
        ]
    )
    assert action.name == "call_traffic"
    with pytest.raises(ValueError):
        select_highest_score([])

