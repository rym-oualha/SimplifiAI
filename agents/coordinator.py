"""
Coordinator Agent for SimplifiAI.

This module assembles all specialized agents into
a sequential workflow.

Workflow
--------
User
 ↓
Search Agent
 ↓
Verification Agent
 ↓
Analysis Agent
 ↓
Accessibility Agent
"""

from google.adk.agents import SequentialAgent

from .search_agent import search_agent
from .verification_agent import verification_agent
from .analysis_agent import analysis_agent
from .accessibility_agent import accessibility_agent


research_concierge = SequentialAgent(
    name="research_concierge",

    description=(
        "Coordinates the complete SimplifiAI "
        "research workflow."
    ),

    sub_agents=[
        search_agent,
        verification_agent,
        analysis_agent,
        accessibility_agent,
    ],
)