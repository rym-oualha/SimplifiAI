# SimplifiAI  
### Adaptive Multi-Agent Research Assistant for Accessible Learning

SimplifiAI is a multi-agent AI system that transforms complex research and web content into clear, structured, and accessible summaries.  
It is designed to support users with different reading needs, including dyslexic users, by providing simplified text and optional audio output.

---

## Overview

SimplifiAI takes a user query and processes it through a sequence of specialized AI agents:

- It gathers information from the web
- It verifies and filters unreliable content
- It analyzes and structures key insights
- It adapts the output to the user’s reading level
- It optionally generates audio output for accessibility

The system is built as a modular multi-agent pipeline using Google ADK.

---

## Features

- Web-based research using Google Search
- Multi-agent pipeline for structured reasoning
- Verification step to filter unreliable or conflicting information
- Adaptive output based on reading level
- Dyslexia-friendly summaries
- Text-to-speech audio generation (WAV output)
- Session memory for preferences and history
- Streamlit-based user interface

---

## AI Agents

### Search Agent
- Uses Google Search to collect relevant information
- Extracts key facts from multiple sources
- Focuses on relevance and coverage

### Verification Agent
- Removes unsupported or unreliable claims
- Identifies conflicting information between sources
- Improves trustworthiness of outputs

### Analysis Agent
- Groups related information
- Extracts key insights and themes
- Structures raw findings into a coherent summary

### Accessibility Agent
- Adapts content based on user reading profile:
  - Dyslexic
  - Student
  - Child
  - Professional
- Simplifies language while preserving meaning
- Formats output for readability

---

## Technology Stack

- Python 3.10+
- Google ADK (Agent Development Kit)
- Gemini 2.5 Flash / Flash Lite
- Google Search tool integration
- Coqui TTS (text-to-speech)
- Streamlit (user interface)
- asyncio + nest_asyncio for async execution

---

## Installation

```bash
git clone https://github.com/your-username/simplifiai.git
cd simplifiai

pip install -r requirements.txt
```
---

## Simple folder structure
SimplifiAI/
│
├── agents/
│   ├── search_agent.py
│   ├── verification_agent.py
│   ├── analysis_agent.py
│   ├── accessibility_agent.py
│   └── coordinator.py
│
├── services/
│   └── runner.py
│
├── tools/
│   ├── memory.py
│   ├── text_utils.py
│   └── tts_tool.py
│
├── models/
│   └── result.py
│
├── app.py
├── config.py
├── requirements.txt
└── README.md