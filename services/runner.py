"""
Core execution service for SimplifiAI.

Responsibilities
----------------
- Execute the multi-agent workflow.
- Collect each agent's output.
- Save conversation history.
- Generate audio summary.
- Return structured results.
"""

from google.adk.runners import InMemoryRunner
from models.result import ResearchResult
from agents.coordinator import research_concierge

from tools.memory import memory
from tools.text_utils import extract_text, clean_text
from tools.tts_tool import generate_audio


class SimplifiAIRunner:
    """
    Executes the complete SimplifiAI workflow.
    """

    def __init__(self):
        self.runner = InMemoryRunner(
            agent=research_concierge
        )

    async def run(self, user_query: str):

        responses = await self.runner.run_debug(
            user_query,
            quiet=True,
        )

        agent_order = [
            "search_agent",
            "verification_agent",
            "analysis_agent",
            "accessibility_agent",
        ]

        outputs = {}

        for agent_name, event in zip(agent_order, responses):

            text = extract_text(event)

            outputs[agent_name] = clean_text(text)

        final_summary = outputs["accessibility_agent"]

        memory.save_query(
            user_query,
            final_summary,
        )

        audio_file = None

        prefs = memory.get_preferences()

        if prefs.get("audio_enabled", True):

            try:

                audio_file = generate_audio(
                    final_summary,
                    filename="summary.wav",
                )

            except Exception as e:

                print(f"TTS Error: {e}")

        return ResearchResult(
            query=user_query,
            search=outputs.get("search_agent", ""),
            verification=outputs.get("verification_agent", ""),
            analysis=outputs.get("analysis_agent", ""),
            summary=final_summary,
            audio_path=audio_file,
        )