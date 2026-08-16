# AI-Powered Digital Forensic Investigation Platform

> AI-assisted digital forensic triage for authorized investigations and synthetic lab evidence.

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/API-FastAPI-009688)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/Frontend-React-61DAFB)](https://react.dev/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57)](https://www.sqlite.org/)
[![Docker](https://img.shields.io/badge/Docker-ready-2496ED)](https://www.docker.com/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

## Overview

A full-stack educational platform for organizing and triaging digital evidence. It combines file forensics, browser-history analysis, network-log analysis, explainable risk scoring, timeline generation, and PDF reporting in one web dashboard.

**Use only with evidence you are authorized to examine. Do not commit real confidential evidence, credentials, private keys, or personal data.**

## Features

- Case management
- MD5 and SHA-256 evidence hashing
- Basic file metadata extraction
- Chromium-style browser-history SQLite parsing
- CSV network-log analysis
- Explainable risk scoring
- Unified investigation timeline
- PDF case reports
- FastAPI REST API + Swagger/OpenAPI
- React dashboard
- SQLite persistence
- Docker deployment
- Synthetic sample data

## Architecture

```text
Investigator
     |
     v
React Dashboard (5173)
     |
     v REST/HTTP
FastAPI Backend (8000)
  |       |        |
  v       v        v
Files  Browser  Network
  \       |       /
   \      |      /
    v     v     v
 Explainable Risk Engine
          |
          v
 Findings + Timeline
          |
          v
     PDF Report
          |
          v
   SQLite / SQLAlchemy
```

See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

## Repository structure

```text
backend/       FastAPI, database, forensics, AI scoring and reports
frontend/      React + Vite dashboard
sample_data/   Synthetic test data
docs/          Architecture, API, roadmap, report and screenshot guides
screenshots/   Add real application screenshots here
```

## Installation

### Prerequisites

Python 3.11+, Node.js 20+, npm and Git. Docker Desktop is optional.

### Backend — Windows PowerShell

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Backend — Linux/macOS

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API: `http://127.0.0.1:8000`  
Swagger: `http://127.0.0.1:8000/docs`

### Frontend

In another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`.

### Docker

From the repository root:

```bash
docker compose up --build
```

## API documentation

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/api/cases` | Create case |
| GET | `/api/cases` | List cases |
| GET | `/api/cases/{id}` | Case details |
| POST | `/api/evidence/file` | Upload and hash evidence |
| POST | `/api/analysis/browser` | Analyze browser History DB |
| POST | `/api/analysis/network` | Analyze network CSV |
| GET | `/api/analysis/{id}/summary` | Case summary |
| GET | `/api/reports/{id}/pdf` | Generate PDF |

Full reference: [`docs/API.md`](docs/API.md). Interactive docs are available at `/docs` when the backend is running.

## Sample/test data

`sample_data/network_logs.csv` is synthetic. `sample_data/manifest.json` documents the dataset. For browser demonstrations, use a copied/test Chromium History database.

## Example forensic report

See [`docs/example-forensic-report.md`](docs/example-forensic-report.md). The live application generates a PDF using `/api/reports/{case_id}/pdf`.

## Screenshots

Run the application and capture the dashboard, case creation, evidence hashing, browser analysis, network analysis, timeline and PDF report. Save them under `screenshots/`. Instructions: [`docs/SCREENSHOTS.md`](docs/SCREENSHOTS.md).

## Risk engine

The first version uses an explainable rule-based scoring engine rather than pretending to be a validated ML detector. Risk levels are LOW (0–39), MEDIUM (40–69) and HIGH (70–100). Scores are triage indicators, not proof of malicious activity.

## Development roadmap

See [`docs/ROADMAP.md`](docs/ROADMAP.md) for the planned v1.0–v3.0 progression, including authentication, chain of custody, PCAP/Event Log support, and a properly evaluated ML pipeline.

## Commit history

For a clean professional GitHub history, use the staged commit plan in [`docs/COMMIT_HISTORY.md`](docs/COMMIT_HISTORY.md) rather than one giant commit.

## Security and forensic disclaimer

This project is for education, authorized investigations and controlled lab environments. Preserve original evidence, document acquisition, verify hashes, maintain chain of custody, and independently validate automated findings before relying on them.

## License

MIT License. See [`LICENSE`](LICENSE).
