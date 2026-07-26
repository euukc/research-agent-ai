#  Autonomous Multi-Agent AI System for Technical Research and Article Generation

An end-to-end, multi-agent AI pipeline built with **Python** and the official **Google GenAI SDK** (`google-genai`). The system automates the production of technical content by orchestrating specialized AI agents in a sequential pipeline: gathering research, structuring logical outlines and generating publication-ready Markdown articles.

---

## Key Takeaways & Technical Learnings

Building this project provided hands-on experience in production-grade AI engineering and software architecture patterns:

* **Orchestration & Pipeline Design:** Designed a sequential multi-agent workflow where the output of one specialized agent serves as the structured input for the next, reducing context drift.
* **Separation of Concerns (SoC):** Structured a clean codebase separating API configuration (`src/config.py`), prompt engineering (`src/prompts/`), execution logic (`src/agents/`), and workflow control (`src/pipeline/`).
* **Prompt Engineering & Role Specialization:** Developed granular System Prompts to enforce strict agent personas, format outputs consistently, and prevent hallucination.
* **Python Packaging & Clean Imports:** Utilized `__init__.py` files across modules to expose clean public interfaces and enable package-level imports.
* **Environment Security & Best Practices:** Enforced strict secret management using `python-dotenv` and isolated environment dependencies with minimal, unpinned production footprints (`requirements.txt`).
* **Cost Efficiency & Performance:** Optimized latency and API usage by leveraging Google's `gemini-2.5-flash` model for high-throughput, low-cost execution.

---

##  Architecture & Workflow

              ┌──────────────────────┐
              │    User Input Topic  │
              └──────────┬───────────┘
                         │
                         ▼
 ┌─────────────────────────────────────────────────┐
 │  Researcher Agent                             │
 │ - Ingests topic and extracts key domains        │
 │ - Generates foundational research data          │
 └───────────────────────┬─────────────────────────┘
                         │
                         ▼
 ┌─────────────────────────────────────────────────┐
 │  Analyst Agent                                │
 │ - Synthesizes raw research insights             │
 │ - Constructs a structured outline & hierarchy   │
 └───────────────────────┬─────────────────────────┘
                         │
                         ▼
 ┌─────────────────────────────────────────────────┐
 │  Writer Agent                                  │
 │ - Transforms outline into long-form content     │
 │ - Outputs publication-ready Markdown            │
 └─────────────────────────────────────────────────┘
