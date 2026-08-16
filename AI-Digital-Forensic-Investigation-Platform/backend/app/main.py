from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import init_db
from .api import cases, evidence, analysis, reports

BASE_DIR = Path(__file__).resolve().parent.parent
for folder in ["data", "uploads", "reports"]:
    (BASE_DIR / folder).mkdir(parents=True, exist_ok=True)

init_db()

app = FastAPI(
    title="AI Digital Forensic Investigation Platform",
    version="1.0.0",
    description="Educational/authorized digital forensic analysis API."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(cases.router, prefix="/api/cases", tags=["Cases"])
app.include_router(evidence.router, prefix="/api/evidence", tags=["Evidence"])
app.include_router(analysis.router, prefix="/api/analysis", tags=["Analysis"])
app.include_router(reports.router, prefix="/api/reports", tags=["Reports"])

@app.get("/")
def root():
    return {"name": "AI Digital Forensic Investigation Platform", "status": "running"}

@app.get("/health")
def health():
    return {"status": "ok"}
