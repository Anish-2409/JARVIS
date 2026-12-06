# JARVIS — Personal AI Assistant

> An evolving personal AI assistant designed to become the foundation of a larger, interconnected AI ecosystem.

## About

JARVIS is a personal AI assistant project that I'm building from the ground up while strengthening my software development, programming, database management, and AI engineering skills.

The long-term goal is to develop an intelligent, modular assistant that supports learning, research, coding, project development, productivity, and personal growth.

This is a long-term engineering project, not just a chatbot.

## Current Features

- **Command-line interface:** Interact with JARVIS through a terminal.
- **Persistent conversation storage:** SQLite database stores conversations across application restarts.
- **Conversation history retrieval:** Loads recent messages from the database.
- **Conversation management:** Clear stored conversation history using a command.
- **Short-term conversational context:** Maintains recent messages during interaction.
- **Modular Python codebase:** Separates assistant logic and database operations.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application and backend |
| SQLite | Persistent conversation storage |
| SQL | Database operations |
| Git & GitHub | Version control and project management |

The technology stack will evolve as the project becomes more capable.

## Project Structure

```text
JARVIS/
│
├── backend/
│   ├── main.py
│   ├── assistant.py
│   └── memory.py
│
├── frontend/
│
├── docs/
│
├── experiments/
│
├── README.md
├── .gitignore
└── .venv/
```

## Getting Started

### Prerequisites

- Python
- Git
- Visual Studio Code (recommended)

### Setup

Clone the repository:

```bash
git clone https://github.com/Anish-2409/JARVIS.git
```

Navigate into the project:

```bash
cd JARVIS
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Run JARVIS from the project root:

```bash
python backend/main.py
```

The current implementation uses Python's standard library, so no additional packages are required for the existing features.

## Long-Term Roadmap

JARVIS is the first building block of a larger personal AI ecosystem.

- [x] Initial Python development environment
- [x] Command-line interaction
- [x] Short-term conversation memory
- [x] SQLite persistent conversation storage
- [ ] Improved database connection and error handling
- [ ] FastAPI backend
- [ ] Abstract LLM client and model-provider flexibility
- [ ] AI-powered conversational capabilities
- [ ] Improved user interface
- [ ] Document-based knowledge retrieval
- [ ] Modular tools and integrations
- [ ] Testing, logging and reliability improvements

## The Larger Vision

JARVIS will eventually become part of a broader AI ecosystem consisting of four specialised components:

- **JARVIS:** Research, learning, coding, technical assistance and project development.
- **FRIDAY:** Personal assistance, scheduling, career opportunities and professional growth.
- **DOUMA:** Repetitive task execution, workflow automation and file management.
- **VISION:** The central orchestration layer that understands user requests and delegates tasks to the appropriate assistants.

The ecosystem will evolve incrementally, with each component developed and tested before introducing complex orchestration.

## Development Philosophy

- Build incrementally rather than overengineering.
- Learn technologies through practical implementation.
- Choose programming languages and tools based on engineering requirements.
- Prioritise functionality, reliability, security and maintainability.
- Understand the code instead of relying on copy-paste implementations.
- Keep personal data and credentials secure.

## Project Status

**Early development — actively building.**

This repository documents the development journey from a basic Python assistant towards a modular, intelligent personal AI ecosystem.

---

*Built as a long-term learning and engineering project.*