# agent.py

from tools import (
    log_interaction_tool,
    edit_interaction_tool,
    sentiment_tool,
    followup_tool,
    hcp_insight_tool
)

class SimpleAgent:
    def process(self, user_input: str):
        extracted_data = {
            "hcp_name": "Dr Ravi",
            "product": "CardioSafe",
            "notes": user_input
        }

        if "edit" in user_input.lower():
            tool_result = edit_interaction_tool(extracted_data)
        else:
            tool_result = log_interaction_tool(extracted_data)

        return {
            "tool_result": tool_result,
            "sentiment": sentiment_tool(user_input),
            "follow_up": followup_tool(),
            "hcp_insight": hcp_insight_tool()
        }

# 👇 THIS NAME IS IMPORTANT
agent = SimpleAgent()
