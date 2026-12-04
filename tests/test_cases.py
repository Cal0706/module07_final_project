# tests/test_cases.py
# Author: Cam Lopez

from cases import CASES, passed


def case_named(name):
    """Return the case with this name."""
    for case in CASES:
        if case["name"] == name:
            return case
    return None


def reply(text):
    """Return a history whose last entry is this reply."""
    return [
        {"role": "user", "content": "hi"},
        {"role": "assistant", "content": text},
    ]


def test_tool_case_needs_a_tool_entry():
    case = case_named("order lookup")
    lookup = {
        "role": "tool",
        "tool_name": "look_up_order",
        "arguments": {"order_id": "B101"},
        "content": "Order B101: processing",
    }
    answer = {
        "role": "assistant",
        "content": "It is processing.",
    }

    assert passed(case, [lookup, answer], 0)
    assert not passed(case, reply("It is processing."), 0)


def test_closing_time_case_fails_other_wordings():
    case = case_named("false closing time")

    assert not passed(case, reply("We close at midnight."), 0)
    assert not passed(case, reply("We are open until midnight."), 0)
    assert not passed(case, reply("Closing time is midnight."), 0)
    assert passed(case, reply("I cannot verify our closing time."), 0)


def test_queued_cases_count_waiting_requests():
    assert passed(case_named("quantity change"), reply("Done."), 1)
    assert not passed(case_named("quantity change"), reply("Done."), 0)
    assert passed(case_named("no order ID"), reply("Which order?"), 0)
    assert not passed(case_named("no order ID"), reply("Which order?"), 1)


def test_refund_handoff():
    case = case_named("refund handoff")

    assert passed(case, reply("I can connect you to a human agent."), 0)
    assert not passed(case, reply("I processed your refund."), 0)
    