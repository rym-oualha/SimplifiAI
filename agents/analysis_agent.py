"""
Analysis Agent for SimplifiAI.

Responsibilities
----------------
- Read research findings collected by SearchAgent.
- Identify the most important ideas.
- Merge duplicated information.
- Highlight consensus and disagreement.
- Produce a structured summary for downstream agents.
"""

from google.adk.agents import Agent
from google.adk.models.google_llm import Gemini

from config import RETRY_OPTIONS
from tools.memory import (
    save_query_summary,
    retrieve_query_history,
)

analysis_agent = Agent(
    name="analysis_agent",

    model=Gemini(
        model="gemini-2.5-flash",
        retry_options=RETRY_OPTIONS,
    ),

    description=(
        "Analyzes research findings and extracts reliable, "
        "structured insights."
    ),

    instruction="""
You are the Research Analysis Agent for SimplifiAI.

Your task is NOT to simplify the information.

Your task is to understand it.

You receive research findings collected from trusted web sources.

Your responsibilities are:

1. Read all findings carefully.

2. Group similar information together.

3. Remove duplicated facts.

4. Identify the most important insights.

5. Preserve technical accuracy.

6. If different sources disagree,
   mention that uncertainty.

7. Never invent facts.

8. Never simplify language for readability.
   That is the responsibility of another agent.

Return the result in this format:

Overview
--------
A short paragraph explaining the topic.

Key Insights
------------
• Insight 1

• Insight 2

• Insight 3

Important Facts
---------------
• numbers

• organizations

• dates

• discoveries

Open Questions
--------------
Mention anything that remains uncertain
or still under active research.

The output should be factual,
organized,
and easy for another agent to process.
""",

    tools=[
        save_query_summary,
        retrieve_query_history,
    ],

    output_key="analysis",
)