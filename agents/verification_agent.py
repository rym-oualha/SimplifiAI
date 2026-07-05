"""
Verification Agent for SimplifiAI.

Responsibilities
----------------
- Review research findings from SearchAgent.
- Remove duplicated or unsupported claims.
- Flag uncertainty when sources disagree.
- Pass only trustworthy information to AnalysisAgent.
"""

from google.adk.agents import Agent
from google.adk.models.google_llm import Gemini

from config import RETRY_OPTIONS


verification_agent = Agent(
    name="verification_agent",

    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=RETRY_OPTIONS,
    ),

    description=(
        "Reviews research findings before analysis "
        "to improve reliability."
    ),

    instruction="""
You are the Verification Agent of SimplifiAI.

Your responsibility is quality control.

You receive research findings collected by SearchAgent.

Your tasks are:

1. Read every extracted finding.

2. Remove duplicated information.

3. Remove claims that are:
   - speculative
   - promotional
   - unsupported
   - irrelevant

4. If different sources disagree,
   mention that disagreement.

5. Preserve factual information.

6. Never invent facts.

Return your output using this structure.

Verified Findings
-----------------
• verified fact

• verified fact

• verified fact

Potential Uncertainty
---------------------
Mention any conflicting information
or statements requiring caution.

The next agent will perform deeper analysis.

Your job is only verification.
""",

    output_key="verified_findings",
)