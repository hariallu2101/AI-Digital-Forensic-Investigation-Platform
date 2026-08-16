# AI-Powered Digital Forensic Investigation Platform

A defensive/educational web application for organizing and analyzing **synthetic or authorized forensic evidence**. It provides:

- Case management
- File hashing and metadata extraction
- Browser-history SQLite analysis
- Network CSV log analysis
- AI-assisted risk scoring
- Investigation timeline
- PDF case report generation

> **Important:** Use this project only with evidence you are authorized to examine. Do not upload real confidential case files, passwords, private keys, or personal data to public repositories.

## Architecture

```text
Investigator
     |
     v
React Dashboard
     |
     v
FastAPI REST API
 |        |          |
File   Browser    Network
Forensics Forensics  Logs
 |        |          |
 +--------+----------+
          |
          v
   Risk/Findings Engine
          |
          v
   Timeline + PDF Report
          |
          v
        SQLite
```

## Requirements

- Python 3.11+
- Node.js 20+
- npm
- Git

## Run the backend

```bash
cd backend
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Linux/macOS:
# source .venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload
```

API: http://127.0.0.1:8000  
Swagger: http://127.0.0.1:8000/docs

## Run the frontend

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend: http://localhost:5173

## Optional Docker

```bash
docker compose up --build
```

## Suggested Git commits

```text
Initial project structure
Add case management API
Add file forensic analysis
Add browser history parser
Add network log analyzer
Add AI risk engine
Add PDF report generator
Add React dashboard
Add Docker support
```

## Evidence handling

For demonstrations, create synthetic files in `sample_data/`. Keep actual evidence outside the Git repository. The application records cryptographic hashes so that later changes can be detected.
