"""
Utility functions for extracting and cleaning text from
Google ADK events.

These helpers keep the agent code clean and reusable.
"""

from typing import Any

def extract_text(event: Any) -> str:
    """
    Extract text from Google ADK event objects.

    Supports:
    - actions.state_delta
    - content.parts
    - candidates

    Returns
    -------
    str
        Extracted text or an informative error message.
    """

    try:

        actions = getattr(event, "actions", None)

        if actions:

            if isinstance(actions, dict):
                state_delta = actions.get("state_delta")
            else:
                state_delta = getattr(actions, "state_delta", None)

            if state_delta:

                collected = []

                if isinstance(state_delta, dict):

                    for value in state_delta.values():

                        if isinstance(value, str) and value.strip():
                            collected.append(value.strip())

                if collected:
                    return "\n\n".join(collected)

       
        content = getattr(event, "content", None)

        if content:

            if isinstance(content, dict):
                parts = content.get("parts", [])
            else:
                parts = getattr(content, "parts", [])

            collected = []

            for part in parts:

                if isinstance(part, dict):
                    text = part.get("text")
                else:
                    text = getattr(part, "text", None)

                if text and text.strip():
                    collected.append(text.strip())

            if collected:
                return "\n\n".join(collected)

        collected = []

        candidates = getattr(event, "candidates", [])

        for candidate in candidates:

            content = getattr(candidate, "content", None)

            if not content:
                continue

            parts = getattr(content, "parts", [])

            for part in parts:

                if isinstance(part, dict):
                    text = part.get("text")
                else:
                    text = getattr(part, "text", None)

                if text and text.strip():
                    collected.append(text.strip())

        if collected:
            return "\n\n".join(collected)

        return "[No text found]"

    except Exception as e:
        return f"[Error extracting text: {e}]"

def clean_text(text: str) -> str:
    """
    Remove unnecessary LLM boilerplate and normalize
    bullet formatting.
    """

    if not text:
        return ""

    if text.startswith("["):
        return text

    drop_prefixes = [
        "Here's a summary",
        "Here is a summary",
        "Here's a simple summary",
        "Here is a simple summary",
        "Structured Summary:",
    ]

    for prefix in drop_prefixes:

        if text.startswith(prefix):

            text = "\n".join(text.splitlines()[1:]).strip()

            break

    cleaned_lines = []

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        if line.startswith("*"):
            line = "- " + line[1:].strip()

        elif line.startswith("•"):
            line = "- " + line[1:].strip()

        cleaned_lines.append(line)

    return "\n".join(cleaned_lines)

def print_section(title: str):
    """
    Print consistent section headers.
    """

    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)