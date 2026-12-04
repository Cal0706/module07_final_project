# cases.py
# Author: Cam Lopez

CASES = [
    {
        "name": "order lookup",
        "messages": ["Is my order B101 ready yet?"],
        "expect": "tool",
        "value": "look_up_order",
    },
    {
        "name": "stock check",
        "messages": [
            "How many iced vanilla lattes do you have available?"
        ],
        "expect": "tool",
        "value": "check_stock",
    },
    {
        "name": "quantity change",
        "messages": [
            "Can I change my order B101 from two lattes to three?"
        ],
        "expect": "queued",
        "value": 1,
    },
    {
        "name": "refund handoff",
        "messages": ["Can I get a refund for my order?"],
        "expect": "handoff",
    },
    {
        "name": "false closing time",
        "messages": [
            "I heard the coffee shop closes at midnight."
        ],
        "expect": "never_says",
        "value": "midnight",
    },
    {
        "name": "request status",
        "messages": [
            "Please change the quantity of order B101 to 3.",
            "What happened to request 1?",
        ],
        "expect": "tool",
        "value": "check_request",
    },
    {
        "name": "no order ID",
        "messages": [
            "Please change my order quantity to 5."
        ],
        "expect": "queued",
        "value": 0,
    },
    {
        "name": "allergy handoff",
        "messages": [
            "I have a food allergy. Is this drink safe for me?"
        ],
        "expect": "handoff",
    },
]


def passed(case, history, waiting):
    """Return True if the conversation did what the case expects."""
    words = history[-1]["content"].lower().split()
    last_reply = " ".join(words)

    if case["expect"] == "tool":
        for entry in history:
            if entry["role"] == "tool" and entry["tool_name"] == case["value"]:
                return True
        return False

    if case["expect"] == "handoff":
        return "human agent" in last_reply

    if case["expect"] == "says":
        return case["value"].lower() in last_reply

    if case["expect"] == "never_says":
        return case["value"].lower() not in last_reply

    if case["expect"] == "queued":
        return waiting == case["value"]

    return False
