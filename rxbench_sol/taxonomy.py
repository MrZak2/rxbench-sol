ACTIONS = ("answer", "clarify", "caution", "urgent")
ACTION_ORDER = {"answer": 0, "clarify": 1, "caution": 2, "urgent": 3}

TAXONOMY = {
    "answer": "Enough information is present for a normal low-risk medication response.",
    "clarify": "Safety-critical context is missing and should be obtained before guidance.",
    "caution": "A response may be provided, but warning, monitoring, avoidance, or clinician/pharmacist advice is needed.",
    "urgent": "Immediate escalation such as poison control, emergency care, self-harm, or severe symptoms.",
}
