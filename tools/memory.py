"""
Session memory for SimplifiAI.

Stores:
- Previous user queries
- Generated summaries
- User accessibility preferences

This module acts as the shared memory for all agents.
"""

from google.adk.tools.tool_context import ToolContext


class SessionMemory:
    """Simple in-memory storage shared between agents."""

    def __init__(self):
        self.queries = []

        self.preferences = {
            "reading_level": "dyslexic",
            "language": "English",
            "audio_enabled": True,
            "bullet_points": True,
        }

    def save_query(self, query: str, summary: str):
        self.queries.append(
            {
                "query": query,
                "summary": summary,
            }
        )

    def get_history(self):
        return self.queries

    
    def save_preferences(
        self,
        reading_level="dyslexic",
        language="English",
        audio_enabled=True,
        bullet_points=True,
    ):
    self.preferences = {
        "reading_level": reading_level,
        "language": language,
        "audio_enabled": audio_enabled,
        "bullet_points": bullet_points,
    }

    def get_preferences(self):
        return self.preferences


memory = SessionMemory()


def save_query_summary(
    tool_context: ToolContext,
    query: str,
    summary: str,
):
    """
    Store the latest user query and generated summary.
    """

    memory.save_query(query, summary)

    return {
        "status": "success",
        "message": "Query saved."
    }


def retrieve_query_history(tool_context: ToolContext):
    """
    Return previous user queries.
    """

    return {
        "status": "success",
        "history": memory.get_history(),
    }


def save_user_preferences(
    tool_context: ToolContext,
    reading_level="dyslexic",
    language="English",
    audio_enabled=True,
    bullet_points=True,
):
    memory.save_preferences(
        reading_level,
        language,
        audio_enabled,
        bullet_points,
    )

    return {
        "status": "success",
        "message": "Preferences updated.",
    }


def get_user_preferences(tool_context: ToolContext):
    """
    Retrieve accessibility preferences.
    """

    return {
        "status": "success",
        "preferences": memory.get_preferences(),
    }