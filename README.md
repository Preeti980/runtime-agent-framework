# Runtime Agent Framework

## Overview

This project is a lightweight Runtime Agent Framework developed as part of the RAPD Solutions assessment.

The application accepts two inputs:

- **N** → Number of recursively nested folders
- **M** → Number of text files inside each folder

Unlike a simple recursive program, this solution models the problem as a **runtime agent orchestration system**.

Each runtime agent:

- Owns exactly one folder level.
- Creates its assigned folder.
- Creates M text files.
- Dynamically creates the next runtime agent only when required.
- Transfers execution to the child agent.
- Waits for the child agent to complete.
- Terminates after its responsibility is finished.

No child agents are created before runtime.

---

# Objective

Demonstrate:

- Runtime Agent Creation
- Parent → Child Agent Orchestration
- Agent Ownership
- Dynamic Runtime Execution
- Recursive Workflow
- Clean Object-Oriented Design

---

# Features

✅ Dynamic Runtime Agent Creation

✅ Parent → Child Runtime Architecture

✅ One Agent Owns One Folder Level

✅ Recursive Folder Generation

✅ Automatic File Generation

✅ Runtime Dashboard

✅ Runtime Statistics

✅ Agent Lifecycle

✅ UUID for Every Runtime Agent

✅ Execution Summary

---

# Project Structure

```
runtime-agent-framework/

│
├── app/
│   ├── __init__.py
│   ├── agent.py
│   ├── orchestrator.py
│   ├── lifecycle.py
│   ├── filesystem.py
│   ├── dashboard.py
│   ├── statistics.py
│   ├── logger.py
│   ├── models.py
│   └── config.py
│
├── output/
│
├── README.md
├── answers.md
├── requirements.txt
└── main.py
```

---

# Agent Lifecycle

Every runtime agent follows the same lifecycle.

```
CREATED

↓

INITIALIZED

↓

PLANNING

↓

RUNNING

↓

CREATING_FOLDER

↓

CREATING_FILES

↓

SPAWNING_CHILD

↓

WAITING

↓

COMPLETED

↓

TERMINATED
```

---

# Runtime Flow

```
User Input
      │
      ▼
Runtime Orchestrator
      │
      ▼
Agent 1
      │
      ▼
Folder1
      │
      ▼
Agent 2
      │
      ▼
Folder2
      │
      ▼
Agent 3
      │
      ▼
Folder3
```

Each child runtime agent is created only by its parent during execution.

---

# Sample Input

```
N = 3

M = 2
```

---

# Expected Output Structure

```
Folder1
│
├── File1.txt
├── File2.txt
│
└── Folder2
    │
    ├── File1.txt
    ├── File2.txt
    │
    └── Folder3
        │
        ├── File1.txt
        └── File2.txt
```

---

# Technologies Used

- Python 3.14
- Object-Oriented Programming
- pathlib
- dataclasses
- UUID
- Logging

---

# Design Decisions

Instead of implementing a simple recursive function, I designed the solution as a Runtime Agent Framework because the assessment specifically requires:

- Runtime agent creation
- Parent-child orchestration
- Agent ownership
- Dynamic execution

This architecture makes the solution easier to extend with AI-based reasoning engines or workflow orchestration frameworks in the future.

---

# Future Improvements

Possible enhancements include:

- AI-powered reasoning using GPT/Claude
- Event-driven communication between agents
- Execution report generation
- Agent persistence
- Workflow engine integration
- Distributed runtime agents
- Docker support
- Unit and integration testing

---

# How to Run

Install dependencies

```bash
pip install -r requirements.txt
```

Run

```bash
python main.py
```

Enter

```
N
M
```

The application will generate the required folder structure inside the **output/** directory.

---

# Author

Priti Chauhan