import pytest
from project import detect_intent, normalize_prompt, route_prompt, score_priority


def test_normalize_prompt():
    assert normalize_prompt("  fix   API   timeout  ") == "fix API timeout"
    with pytest.raises(ValueError):
        normalize_prompt("   ")
    with pytest.raises(TypeError):
        normalize_prompt(123)


def test_detect_intent():
    assert detect_intent("Fix crash bug in login handler") == "bug"
    assert detect_intent("Revise CS50P unit tests and practice problems") == "study"
    assert detect_intent("Maybe explore a voice assistant feature later") == "idea"
    assert detect_intent("Deploy portfolio updates to server") == "task"


def test_score_priority():
    assert score_priority("Fix crash bug in login", "bug") == "high"
    assert score_priority("Submit assignment today", "task") == "high"
    assert score_priority("Read documentation chapter", "study") == "medium"
    assert score_priority("Brainstorm new CLI theme", "idea") == "low"


def test_route_prompt():
    routed = route_prompt("  Urgent: fix timeout bug in worker  ")
    assert routed["cleaned_prompt"] == "Urgent: fix timeout bug in worker"
    assert routed["intent"] == "bug"
    assert routed["priority"] == "high"
    assert "Reproduce error" in routed["recommended_action"]
