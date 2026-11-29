# DevTrace AI 🔍

> **🚀 Live Deployed App:** [https://devtrace-ai.onrender.com](https://devtrace-ai.onrender.com)

An autonomous software understanding, bug localization, and closed-loop verification assistant for Python projects.

DevTrace AI scans codebases, extracts structural function boundaries using Python's Abstract Syntax Tree (`ast`), localizes failing assertions from `pytest` telemetry, synthesizes targeted repairs with Google Gemini, and verifies every patch in a closed feedback loop with automatic rollback protection.

---

## 🚀 Key Highlights

- **Deterministic AST Localization:** Extracts exact function, method, class, and line boundaries directly from Python's compiler AST without fuzzy token guessing.
- **Multi-Bug Closed-Loop Repair:** Supports single-bug and multi-bug repositories with fast batch synthesis, per-patch verification, and automatic rollback on regressions.
- **Live GitHub Auto-Cloning & Reset:** Clone any public Python GitHub repository directly from the sidebar, inspect faults, repair them, and reset to the baseline with one click.
- **Language-Support Guard:** Cleanly detects non-Python repositories and notifies the user instead of failing on test collection.
- **Interactive AI Debug Assistant:** Conversational Gemini-powered assistant for bug root-cause explanations, AST walkthroughs, and general engineering queries.
- **5 Built-in Domain Benchmarks:** `calculator`, `shopping_cart`, `user_validator`, `tic_tac_toe`, and `task_manager`.

---

## 🛠️ Tech Stack

- **Static Code Analysis:** Python `ast` Standard Library
- **AI Reasoning & Chat:** Google Gemini API (`google-genai`)
- **Test Automation:** `pytest` Subprocess Runner
- **Dashboard UI:** Streamlit (Honey Gold Light Theme)
- **Backend API:** FastAPI + Uvicorn

---

## 📁 Project Structure

```text
devtrace-ai/
├── .streamlit/       # Streamlit theme configuration
├── backend/          # FastAPI REST backend (/api/scan, /api/repair)
├── benchmarks/       # 5 curated Python benchmark suites with pytest tests
├── core/             # AST parser, test runner, Gemini fix engine & orchestrator
├── ui/               # Streamlit interactive dashboard & AI assistant
├── .env.example      # Environment variable template (GEMINI_API_KEY)
├── requirements.txt  # Python dependencies
├── run_project.bat   # One-click Windows launcher
└── README.md         # Project documentation
```

---

## ⚙️ Quick Start (Local Setup)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Archita-26/DevTrace-AI.git
   cd DevTrace-AI
   ```
2. **Create virtual environment & install dependencies:**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. **Configure API Key:**
   Copy `.env.example` to `.env` and add your `GEMINI_API_KEY`.
4. **Launch the Dashboard:**
   ```bash
   python -m streamlit run ui/app.py
   ```
   *(On Windows, you can also double-click `run_project.bat`.)*

---

## 🌐 Sample External Test Repositories

Paste any of these public URLs into the sidebar's **Paste Your GitHub URL** box to test external repository cloning and repair:
- **Banking Suite (8 bugs / 12 tests):** `https://github.com/Archita-26/devtrace-test-banking`
- **Analytics Suite (8 bugs / 12 tests):** `https://github.com/Archita-26/devtrace-test-analytics`
- **Web JS Sample (Non-Python language check):** `https://github.com/Archita-26/devtrace-test-web-js`

---

## 👥 Team & Contributors
- **Archita Temre** ([@Archita-26](https://github.com/Archita-26))
- **Abhijeet Sharma** ([@abhijeetsharma77](https://github.com/abhijeetsharma77))
- **Jatin Aserkar** ([@jatinaserkar](https://github.com/jatinaserkar))
- **Himanshu Jain** ([@jn-himanshu07](https://github.com/jn-himanshu07))
