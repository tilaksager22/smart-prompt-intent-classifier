import argparse
import re
import sys

INTENT_KEYWORDS = {
    "bug": {"bug", "error", "fix", "crash", "broken", "fail", "failed", "timeout", "issue"},
    "study": {"study", "learn", "revise", "revision", "practice", "problem", "course", "exam", "read"},
    "task": {"build", "create", "add", "update", "write", "deploy", "test", "submit", "complete"},
    "idea": {"idea", "explore", "maybe", "someday", "concept", "brainstorm", "try"},
}

URGENT_TOKENS = {"urgent", "asap", "today", "now", "critical", "blocker", "deadline"}
HIGH_PRIORITY_INTENTS = {"bug"}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Smart Prompt & Task Intent Classifier CLI")
    parser.add_argument("prompt", help="Raw prompt, task, or note to classify")
    parser.add_argument("--json-like", action="store_true", help="Print key-value summary lines")

    args = parser.parse_args(argv)
    result = route_prompt(args.prompt)

    if args.json_like:
        for key, value in result.items():
            print(f"{key}: {value}")
    else:
        print(f"Prompt   : {result['cleaned_prompt']}")
        print(f"Intent   : {result['intent']}")
        print(f"Priority : {result['priority']}")
        print(f"Action   : {result['recommended_action']}")


def normalize_prompt(text):
    if not isinstance(text, str):
        raise TypeError("Prompt must be a string")
    cleaned = re.sub(r"\s+", " ", text.strip())
    if not cleaned:
        raise ValueError("Prompt cannot be empty")
    return cleaned


def detect_intent(cleaned_text):
    normalized = normalize_prompt(cleaned_text).lower()
    tokens = set(re.findall(r"[a-z0-9_]+", normalized))

    best_intent = "task"
    best_score = 0

    for intent, keywords in INTENT_KEYWORDS.items():
        score = len(tokens & keywords)
        if score > best_score:
            best_score = score
            best_intent = intent

    return best_intent


def score_priority(cleaned_text, intent):
    normalized = normalize_prompt(cleaned_text).lower()
    tokens = set(re.findall(r"[a-z0-9_]+", normalized))

    if tokens & URGENT_TOKENS or intent in HIGH_PRIORITY_INTENTS:
        return "high"
    if intent in {"study", "task"}:
        return "medium"
    return "low"


def route_prompt(raw_text):
    cleaned = normalize_prompt(raw_text)
    intent = detect_intent(cleaned)
    priority = score_priority(cleaned, intent)

    actions = {
        "bug": "Reproduce error, inspect logs/traceback, and add a regression test.",
        "study": "Break topic into a focused session and solve practice problems.",
        "task": "Define clear output and complete the smallest working step first.",
        "idea": "Save to backlog notes and outline a quick proof-of-concept.",
    }

    return {
        "cleaned_prompt": cleaned,
        "intent": intent,
        "priority": priority,
        "recommended_action": actions[intent],
    }


if __name__ == "__main__":
    sys.exit(main())
