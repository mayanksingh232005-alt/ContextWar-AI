# ContextWar AI

### Evidence-Based Context Reasoning and Decision System

ContextWar AI is a decision-support system designed to evaluate cases using multiple documents, identify conflicting information, prioritize correction records, and return decisions supported by relevant evidence.

Instead of relying on a single document, the system processes available records and applies structured reasoning rules to produce one of three outcomes:

- `eligible`
- `ineligible`
- `insufficient_info`

## Problem Statement

Real-world decisions often depend on information scattered across multiple documents. These documents may contain outdated records, corrections, conflicting values, incomplete information, or policies with different levels of authority.

ContextWar AI aims to address this challenge through structured document processing and evidence-based decision-making.

## Key Features

- **Multi-document processing:** Accepts multiple policy and record documents.
- **Document classification:** Identifies final policies, student records, corrections, and draft policies.
- **Correction priority:** Gives correction records priority over regular student records.
- **Conflict detection:** Identifies conflicting values across regular records.
- **Missing information handling:** Returns `insufficient_info` when required information cannot be established.
- **Evidence-backed decisions:** Returns document IDs supporting the decision.
- **Interactive dashboard:** Provides a web interface for submitting and evaluating cases.
- **REST API:** Exposes the evaluation engine through FastAPI.

## Decision Outcomes

| Decision | Meaning |
|---|---|
| `eligible` | Available information satisfies the policy conditions. |
| `ineligible` | At least one established condition is not satisfied. |
| `insufficient_info` | Required information is missing or conflicting. |

## System Architecture

```text
User Input
    |
    v
FastAPI Interface
    |
    v
Document Agent
    |
    v
Document Classification
    |
    v
Unified Reasoning Engine
    |
    v
Policy and Record Evaluation
    |
    v
Decision + Supporting Evidence
```

## Technology Stack

- Python 3.12
- FastAPI
- Pydantic
- Uvicorn
- Pytest
- HTML, CSS and JavaScript
- Vercel

## Live Demo

**Dashboard:** https://context-war-ai.vercel.app/

**API Documentation:** https://context-war-ai.vercel.app/docs

## API Usage

### Endpoint

`POST /evaluate`

### Sample Request

```json
{
  "case_id": "CASE001",
  "question": "Is the student eligible?",
  "documents": [
    {
      "id": "D1",
      "content": "Final policy: CGPA must be at least 7.0 and students must have zero active backlogs."
    },
    {
      "id": "D2",
      "content": "Student academic record: CGPA is 8.2 and has zero active backlogs."
    }
  ]
}
```

### Sample Response

```json
{
  "decision": "eligible",
  "evidence": [
    "D1",
    "D2"
  ]
}
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/mayanksingh232005-alt/ContextWar-AI.git
cd ContextWar-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the application

```bash
uvicorn app.main:app --reload
```

Open:

`http://127.0.0.1:8000/`

API documentation:

`http://127.0.0.1:8000/docs`

## Automated Testing

Run:

```bash
python -m pytest tests/test_reasoning_engine.py -v
```

### Current Test Coverage

| Test Scenario | Result |
|---|---|
| Eligible student | PASS |
| Low CGPA | PASS |
| Active backlogs | PASS |
| Missing information | PASS |
| Conflicting records | PASS |
| Correction priority | PASS |

**Latest local test result: 6 passed.**

## Project Structure

```text
ContextWar-AI/
├── app/
│   ├── agents/
│   │   └── document_agent.py
│   ├── engine/
│   │   └── reasoning.py
│   ├── models/
│   │   └── schemas.py
│   ├── static/
│   │   └── index.html
│   └── main.py
├── tests/
│   └── test_reasoning_engine.py
├── requirements.txt
├── .python-version
└── README.md
```

## Limitations

- The current reasoning engine uses structured rules and regular-expression-based extraction.
- Document classification relies on predefined text patterns.
- Correction records are prioritized, but chronology and explicit relationships between records are not yet fully resolved.
- The current implementation is a prototype and should not be treated as an autonomous authority for high-stakes decisions.

## Deployment

The project is connected to GitHub and deployed on Vercel. Changes pushed to the configured `main` branch can trigger automatic deployments.

Repository: https://github.com/mayanksingh232005-alt/ContextWar-AI

## AI Usage

AI assistance was used during development for code guidance, debugging, test-case design, and documentation. See `PROMPTS.md` for the development prompt log.

---

**ContextWar AI — Making decisions traceable through evidence.**

## Deployment Verification

- **Platform:** Vercel
- **Production URL:** https://context-war-ai.vercel.app/
- **API Documentation:** https://context-war-ai.vercel.app/docs
- **GitHub Branch:** main
- **Latest GitHub Commit:** fb586f7

### Verified API Test

- **Input:** Final policy requiring CGPA of at least 7.0 and zero active backlogs; student record showing CGPA 8.2 and zero active backlogs.
- **Output Decision:** `eligible`
- **Supporting Evidence:** `D1`, `D2`
- **HTTP Status:** `200 OK`
