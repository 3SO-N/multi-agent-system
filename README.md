# Multi-Agent Research System — CrewAI Orchestration

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![CrewAI](https://img.shields.io/badge/CrewAI-0.80.0-orange)
![LangChain](https://img.shields.io/badge/LangChain-0.3.7-green)
![GPT-4o](https://img.shields.io/badge/OpenAI-GPT--4o-412991?logo=openai)
![DuckDuckGo](https://img.shields.io/badge/Search-DuckDuckGo-DE5833?logo=duckduckgo)
![Multi-Agent](https://img.shields.io/badge/Architecture-Multi--Agent-blueviolet)

---

## Overview

A multi-agent pipeline that accepts a natural-language research query and returns a polished, structured Markdown report. Four specialized AI agents collaborate in sequence — each with a distinct responsibility — coordinated by a central orchestrator. The system performs live web search, synthesizes findings, produces a full draft, and refines it through an automated review pass before saving the final document.

---

## Agent Architecture

```
User Query
    │
    ▼
OrchestratorAgent
    │
    ├──► ResearcherAgent  ──► DuckDuckGo web search → summarized findings
    │
    ├──► AnalystAgent     ──► pattern extraction, insights, recommendations
    │
    ├──► WriterAgent      ──► structured Markdown report draft
    │
    └──► ReviewerAgent    ──► quality review, clarity & coherence polish
                                        │
                                        ▼
                               Final Report (.md)
                             saved to outputs/reports/
```

---

## Agent Roles

| Agent | Role | Tools / Capabilities |
|---|---|---|
| **OrchestratorAgent** | Manages the end-to-end pipeline; instantiates and sequences all sub-agents | OpenAI client, pipeline coordination |
| **ResearcherAgent** | Searches the web for relevant information and summarizes findings | DuckDuckGo Search (`duckduckgo-search`), GPT-4o-mini |
| **AnalystAgent** | Analyzes research output; extracts trends, key insights, strengths/weaknesses, and recommendations | GPT-4o-mini |
| **WriterAgent** | Drafts a full structured report in Markdown from the research and analysis | GPT-4o-mini |
| **ReviewerAgent** | Reviews the draft for clarity, logical flow, accuracy, and professional style; outputs the final version | GPT-4o-mini |

---

## How It Works

1. **Input** — The user provides a research topic via CLI argument (`--query`) or interactive prompt.
2. **Research** — `ResearcherAgent` queries DuckDuckGo for up to 5 live web results, then asks GPT-4o-mini to produce a concise, source-aware summary.
3. **Analysis** — `AnalystAgent` receives the query and research summary, then extracts key patterns, critical insights, and actionable recommendations.
4. **Writing** — `WriterAgent` combines the research and analysis into a complete Markdown report with standard sections: Executive Summary, Introduction, Key Findings, Analysis, Conclusion, and References.
5. **Review** — `ReviewerAgent` polishes the draft, improving clarity, coherence, scientific accuracy, and professional tone without altering the structure.
6. **Output** — The final report is saved as a `.md` file under `outputs/reports/` with the query topic embedded in the filename.

---

## Setup

1. Copy the environment template and add your OpenAI API key:

```bash
OPENAI_API_KEY=your-key-here
```

2. Install dependencies:

```bash
pip install crewai==0.80.0 langchain==0.3.7 langchain-community==0.3.7 langchain-openai==0.2.9 duckduckgo-search==6.3.7 openai==1.51.0 python-dotenv==1.0.1
```

3. Run the system:

```bash
python src/main.py --query "The impact of large language models on software engineering"
```

Or launch in interactive mode:

```bash
python src/main.py
```

---

## Sample Output

The pipeline produces a structured Markdown report saved to `outputs/reports/`. Below is the skeleton every report follows:

```markdown
# Report Title

## Executive Summary
Brief high-level overview of findings.

## Introduction
Background and scope of the topic.

## Key Findings
Bullet-pointed or sectioned primary results from research.

## Analysis and Discussion
Patterns, trends, comparative insights, and critical observations.

## Conclusion and Recommendations
Final takeaways and actionable next steps.

## References and Sources
URLs and titles collected during the web search phase.
```

---

## Project Structure

```
MultiAgentSystem/
├── src/
│   ├── main.py            # Entry point — CLI argument parsing, pipeline trigger
│   ├── orchestrator.py    # OrchestratorAgent — coordinates all sub-agents
│   ├── researcher.py      # ResearcherAgent — web search + summarization
│   ├── analyst.py         # AnalystAgent — pattern extraction and insights
│   ├── writer.py          # WriterAgent — structured Markdown report drafting
│   ├── reviewer.py        # ReviewerAgent — quality review and final polish
│   ├── tools.py           # Shared tools: web_search, format_results, save_report
│   ├── utils.py           # Shared utilities: OpenAI client, logging, directory setup
│   └── __init__.py
├── outputs/
│   └── reports/           # Generated .md reports saved here
├── logs/
│   └── system.log         # Runtime logs
└── .env.example           # Environment variable template
```

---

## Tech Stack

| Component | Library / Service |
|---|---|
| Agent Orchestration | CrewAI 0.80.0 |
| LLM Framework | LangChain 0.3.7, LangChain-Community 0.3.7, LangChain-OpenAI 0.2.9 |
| Language Model | OpenAI GPT-4o-mini via `openai` 1.51.0 |
| Web Search | DuckDuckGo Search 6.3.7 |
| Environment Management | python-dotenv 1.0.1 |
| Language | Python 3.11 |
| Report Format | Markdown (`.md`) |
