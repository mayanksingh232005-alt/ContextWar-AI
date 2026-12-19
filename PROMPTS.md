# AI Development Log — ContextWar AI

## Project Overview

ContextWar AI is an evidence-based context reasoning and decision-support prototype developed for the Klymb Hackathon, Problem Statement 1: Context War.

AI assistance was used during development for debugging, implementation guidance, test design, and documentation.

## AI-Assisted Development

### 1. Project Architecture
**Prompt:** Help design a modular document-processing and reasoning system using Python and FastAPI.

**Usage:** Used to plan the separation of document processing, reasoning logic, data models, and API endpoints.

### 2. Document Classification
**Prompt:** Help implement document classification for final policies, draft policies, student records, and correction records.

**Usage:** Used to develop keyword-based document classification.

### 3. Reasoning Engine
**Prompt:** Help implement a reasoning engine that evaluates policy requirements against student records and returns eligible, ineligible, or insufficient information.

**Usage:** Used for the initial structured decision logic and evidence selection.

### 4. Conflict Handling
**Prompt:** Help identify conflicting values across multiple student records and handle correction records.

**Usage:** Used to implement conflict detection and correction-priority behaviour.

### 5. API Development
**Prompt:** Help build a FastAPI endpoint that accepts a case ID, question, and multiple documents, then returns a structured decision and supporting evidence.

**Usage:** Used for API implementation and request/response validation.

### 6. Dashboard Development
**Prompt:** Help create a simple web dashboard for submitting multiple documents and displaying decisions with supporting evidence.

**Usage:** Used to develop the HTML, CSS, and JavaScript frontend.

### 7. Debugging
**Prompt:** Help debug duplicate evidence IDs and improve the consistency of the reasoning engine output.

**Usage:** Used to identify and fix duplicate evidence in the final response.

### 8. Automated Testing
**Prompt:** Help design automated test cases for eligibility, low CGPA, active backlogs, missing information, conflicting records, and correction priority.

**Usage:** Used to create six pytest test cases for the current reasoning engine.

### 9. Documentation
**Prompt:** Help prepare project documentation, API usage instructions, setup steps, and test results.

**Usage:** Used to prepare README.md and this AI development log.

## Human Contribution

The developer:
- Set the project direction and selected the implementation approach.
- Created and maintained the project environment.
- Ran the application and tested API endpoints.
- Evaluated dashboard behaviour using different document scenarios.
- Reviewed and integrated AI-assisted code.
- Ran automated tests and verified the results.
- Managed GitHub commits and deployment.

## Verification

The current reasoning engine passed six local automated tests:

- Eligible student
- Low CGPA
- Active backlogs
- Missing information
- Conflicting student records
- Correction priority

**Test result:** 6 passed.

## Transparency

AI assistance supported development, but the project remains a prototype with rule-based document classification and reasoning. Its outputs should be validated before use in real-world high-stakes decisions.