# SimplifiAI - Agent Skills Specification

This document describes the actual runtime behavior of each skill used in SimplifiAI agents.

---

## Overview

Each agent in SimplifiAI is equipped with one or more skills.

A skill is a functional capability that defines:
- What the agent does when the skill is invoked
- What inputs it expects
- What outputs it produces
- How it contributes to the overall pipeline

---

# 🔍 Search Skill

## Name
search_skill

## Invoked By
Search Agent

## Purpose
Retrieve relevant information from the web based on a user query.

## Behavior
When invoked, this skill:
- Takes a user query
- Performs a structured web search
- Extracts relevant information from multiple sources
- Filters out irrelevant or duplicate results

## Input
- query (string): user question or topic

## Output
- research_findings (string):
  Structured collection of facts grouped by source

## Example Output
Source: IBM Research  
- Quantum error correction improvements  
- Increased stability in qubit systems  

Source: Google Research  
- Advances in quantum simulation  
- Improved AI training efficiency

---

# 🧪 Verification Skill

## Name
verify_skill

## Invoked By
Verification Agent

## Purpose
Validate and filter research findings for reliability.

## Behavior
When invoked, this skill:
- Reviews extracted research content
- Removes unsupported or speculative claims
- Identifies contradictions between sources
- Flags uncertain or low-confidence statements

## Input
- text (string): raw research findings

## Output
- verified_text (string):
  Cleaned and filtered information

## Example Behavior
Removes:
- “Quantum computers will replace GPUs next year”
- Unsupported blog speculation

Keeps:
- Peer-reviewed or reputable research findings

---

# 🧠 Analysis Skill

## Name
analyze_skill

## Invoked By
Analysis Agent

## Purpose
Transform verified information into structured insights.

## Behavior
When invoked, this skill:
- Groups related information
- Extracts key themes and insights
- Identifies patterns across sources
- Produces structured summaries

## Input
- text (string): verified research content

## Output
- analysis_input (string):
  Structured insights and categorized findings

## Output Structure
- Overview of topic
- Key insights
- Important facts
- Emerging trends or open questions

---

# ♿ Accessibility Skill

## Name
accessibility_skill

## Invoked By
Accessibility Agent

## Purpose
Adapt content for different reading levels and accessibility needs.

## Behavior
When invoked, this skill:
- Adjusts language complexity based on user profile
- Converts technical terms into simple explanations
- Formats output using short sentences and bullet points
- Preserves meaning while reducing cognitive load

## Input
- text (string): analyzed content
- level (string): reading profile

## Supported Levels
- dyslexic
- student
- child
- professional

## Output
- adapted_text (string): simplified or adapted content

## Adaptation Rules

### Dyslexic
- Very short sentences
- Bullet points preferred
- Simple vocabulary only

### Child
- Educational tone
- Simple explanations
- Analogies encouraged

### Student
- Balanced detail and clarity

### Professional
- Technical accuracy preserved
- Clear structured formatting

---

# 🔊 TTS Skill (System Capability)

## Name
text_to_speech_skill

## Invoked By
Pipeline Runner

## Purpose
Convert final summary into audio format.

## Behavior
When invoked, this skill:
- Converts text into spoken audio
- Saves output as WAV file
- Ensures accessibility for auditory learners

## Input
- text (string)

## Output
- audio_path (string)

---

# 🧩 System-Level Skill Summary

SimplifiAI is built on the following core skills:

| Skill | Purpose |
|------|--------|
| search_skill | Web information retrieval |
| verify_skill | Fact validation and filtering |
| analyze_skill | Insight extraction and structuring |
| accessibility_skill | Reading-level adaptation |
| text_to_speech_skill | Audio generation |

---

# 🏁 Summary

Skills in SimplifiAI represent executable capabilities that transform raw user queries into structured, verified, and accessible knowledge.

Each skill is designed to be:
- Modular
- Reusable
- Explainable
- Aligned with a single responsibility principle

This enables a robust multi-agent architecture suitable for real-world deployment.