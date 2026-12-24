# AI Job Interview Simulator

## Purpose

This project simulates an interview for an entry-level
business position involving artificial intelligence.

## How to use

1. Open this project folder in VS Code.
2. Install the Codex extension and sign in.
3. Open a local Codex chat.
4. Type "Start an interview."

The simulator asks four questions of increasing difficulty
and provides feedback at the end.

## Knowledge base

The knowledge base is based on 25 assigned YouTube video
transcripts and 10 Anthropic Academy lesson files.

Three short Anthropic exercises were not retrieved.
The main reading topics were collected from Anthropic's
public course website.

Source summaries and references are available in
knowledge_base/course_notes.md.

## Collecting the original materials

Install the required Python packages:

```bash
pip install youtube-transcript-api beautifulsoup4 requests
```

Run:

```bash
python download_transcripts.py
python download_anthropic.py
```

Original course materials are kept locally.

## Interview instructions

AGENTS.md and SKILL.md define the interview procedure,
question difficulty and final feedback.

The interview transcripts are submitted separately.