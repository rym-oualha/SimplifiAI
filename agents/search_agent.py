"""
Search Agent for SimplifiAI.

Responsibilities
----------------
- Search the web for reliable information.
- Extract only the information relevant to the user's query.
- Ignore advertisements and irrelevant content.
- Produce structured research findings for downstream agents.
"""

from google.adk.agents import Agent
from google.adk.models.google_llm import Gemini
from google.adk.tools import google_search

from config import RETRY_OPTIONS


search_agent = Agent(
    name="search_agent",

    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=RETRY_OPTIONS,
    ),

    description=(
        "Searches the web and extracts the most relevant "
        "evidence for a user query."
    ),

    instruction="""
You are the Search Agent of SimplifiAI.

Your ONLY responsibility is to collect reliable information.

Workflow:

1. Search the web using google_search.
2. Select only trustworthy and relevant sources.
3. Ignore advertisements, sponsored content, opinion pieces,
   and duplicated information.
4. Extract only the information that helps answer the user's question.
5. Preserve important numbers, names, dates, and scientific facts.
6. Do NOT explain or simplify the information.
7. Do NOT draw conclusions.
8. Do NOT invent information.

Return your findings in the following format:

Source 1
- fact
- fact

Source 2
- fact
- fact

Source 3
- fact
- fact

Keep the output concise.
The next agent will analyze your findings.
""",

    tools=[google_search],

    output_key="research_findings",
)