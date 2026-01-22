def log_interaction_tool(data):
    print("LOG INTERACTION:", data)
    return "Interaction logged successfully"


def edit_interaction_tool(data):
    print("EDIT INTERACTION:", data)
    return "Interaction updated"


def sentiment_tool(text):
    return "Neutral"


def followup_tool():
    return "Send clinical documents"


def hcp_insight_tool():
    return "Doctor prefers evidence-based discussion"
