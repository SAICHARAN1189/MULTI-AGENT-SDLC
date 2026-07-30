# 🤖 Multi-Agent SDLC Platform

An autonomous **Multi-Agent Software Development Life Cycle (SDLC)** web application built with **Flask**, **Groq AI**, and standard web technologies. This system simulates a full software development team by chaining 5 specialized AI agents together to transform a plain-English project idea into a complete software specification, system design, implementation code, unit test suite, and final code review.

---

## 🌟 Key Features

- **5-Agent Autonomous Pipeline**:
  1. 📋 **Requirements Analyst Agent**: Translates raw ideas into structured user stories, functional requirements, and acceptance criteria.
  2. 🏗️ **System Architect Agent**: Generates architecture diagrams, database schemas, API specs, and technical stack recommendations.
  3. 💻 **Developer Agent**: Writes clean, modular, and production-ready source code adhering to design specifications.
  4. 🧪 **QA Engineer Agent**: Crafts comprehensive unit/integration test cases, edge cases, and security test plans.
  5. 🔍 **Code Reviewer Agent**: Conducts final code audits, performance checks, test coverage analysis, and gives deployment approval.
- **Dual Execution Modes**:
  - **Full Automated Pipeline**: Run all 5 agents in sequence automatically.
  - **Step-by-Step Mode**: Trigger individual agents independently for granular control.
- **Interactive Web Interface**: Clean, real-time dashboard built with HTML, CSS, and JavaScript.
- **Blazing Fast AI**: Powered by **Groq API** running high-speed LLM models (`openai/gpt-oss-120b`).

---

## 🔄 SDLC Pipeline Flow

```text
  [ User Idea ]
        │
        ▼
 📋 Requirements Analyst  ──► Requirements Document (User Stories, Scope)
        │
        ▼
 🏗️ System Architect       ──► Architecture, API Spec, DB Schema
        │
        ▼
 💻 Developer Agent        ──► Production Source Code
        │
        ▼
 🧪 QA Engineer Agent      ──► Test Suites & Edge-Case Audits
        │
        ▼
 🔍 Code Reviewer Agent    ──► Code Quality Review & Deployment Verdict
        │
        ▼
  [ Final SDLC Deliverable ]
```

---

## 📁 Project Structure

```text
MULTI-AGENT SDLC/
├── agents/
│   ├── __init__.py           # Package initializer
│   ├── groq_client.py        # Groq API bridge & LLM caller
│   ├── pipeline.py           # Orchestrator running all 5 agents sequentially
│   ├── requirements_agent.py # Agent 1: Requirements Analyst
│   ├── design_agent.py       # Agent 2: System Architect
│   ├── code_agent.py         # Agent 3: Developer
│   ├── test_agent.py         # Agent 4: QA Engineer
│   └── review_agent.py       # Agent 5: Code Reviewer
├── templates/
│   └── index.html            # Frontend dashboard UI
├── .env                      # API keys (ignored by git)
├── .gitignore                # Git ignore configuration
├── app.py                    # Flask server entry point & REST API
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation
```

---

## 🛠️ Tech Stack

- **Backend**: Python 3.10+, Flask
- **AI / LLM Engine**: Groq SDK (`openai/gpt-oss-120b` model)
- **Frontend**: HTML5, CSS3, JavaScript (Fetch API)
- **Environment Management**: `python-dotenv`

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.10** or higher installed.
- A **Groq API Key** (Get one free at [console.groq.com](https://console.groq.com/)).

### Installation

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/SAICHARAN1189/MULTI-AGENT-SDLC.git
   cd MULTI-AGENT-SDLC
   ```

2. **Create & Activate Virtual Environment**:
   - **Windows**:
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
   - **macOS / Linux**:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables**:
   Create a `.env` file in the root directory and add your Groq API key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

---

## 🖥️ Running the Application

1. Start the Flask server:
   ```bash
   python app.py
   ```

2. Open your web browser and navigate to:
   ```text
   http://localhost:5000
   ```

3. Enter your software idea (e.g., *"Build a real-time collaborative task manager"*) and click **Run Pipeline**.

---

## 📡 API Endpoints

| Endpoint | Method | Description | Sample Payload |
| :--- | :--- | :--- | :--- |
| `/` | `GET` | Renders the main Web Dashboard UI | N/A |
| `/api/run-pipeline` | `POST` | Executes all 5 agents in sequence | `{ "idea": "Build a todo app" }` |
| `/api/run-agent/<name>` | `POST` | Runs a single specific agent | `{ "input": "...", "test_results": "..." }` |

---

## 🔒 Security & Privacy

- `.env` is listed in `.gitignore` to protect your secret API keys from being accidentally committed.
- Always keep your `GROQ_API_KEY` private.

---

## 📜 License

This project is open source and available under the [MIT License](LICENSE).
