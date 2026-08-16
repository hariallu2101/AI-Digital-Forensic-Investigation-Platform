from pathlib import Path
from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Case, Finding, TimelineEvent
from ..forensics.browser_parser import parse_browser_history
from ..forensics.network_parser import parse_network_csv
from ..ai.risk_model import score_browser, score_network

router = APIRouter()
BASE_DIR = Path(__file__).resolve().parent.parent.parent
TEMP_DIR = BASE_DIR / "uploads"
TEMP_DIR.mkdir(exist_ok=True)

@router.post("/browser")
async def analyze_browser(
    case_id: int = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    if not db.get(Case, case_id):
        raise HTTPException(404, "Case not found")
    path = TEMP_DIR / f"browser_{case_id}_{Path(file.filename or 'History').name}"
    path.write_bytes(await file.read())

    result = parse_browser_history(path)
    risk = score_browser(result)

    finding = Finding(
        case_id=case_id,
        source="Browser Forensics",
        severity=risk["severity"],
        score=risk["score"],
        title="Browser activity risk assessment",
        details="; ".join(risk["reasons"]) or "No high-risk indicators detected."
    )
    db.add(finding)

    for row in result["visits"][:100]:
        db.add(TimelineEvent(
            case_id=case_id,
            event_time=row["last_visit"],
            source="Browser History",
            description=f'{row["title"] or "(no title)"} — {row["url"]}'
        ))
    db.commit()

    return {"analysis": result, "risk": risk}

@router.post("/network")
async def analyze_network(
    case_id: int = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    if not db.get(Case, case_id):
        raise HTTPException(404, "Case not found")
    path = TEMP_DIR / f"network_{case_id}_{Path(file.filename or 'network.csv').name}"
    path.write_bytes(await file.read())

    result = parse_network_csv(path)
    risk = score_network(result)

    db.add(Finding(
        case_id=case_id,
        source="Network Analysis",
        severity=risk["severity"],
        score=risk["score"],
        title="Network log risk assessment",
        details="; ".join(risk["reasons"]) or "No high-risk indicators detected."
    ))
    for row in result["events"][:100]:
        db.add(TimelineEvent(
            case_id=case_id,
            event_time=row.get("timestamp", ""),
            source="Network Logs",
            description=f'{row.get("src_ip","?")} → {row.get("dst_ip","?")}:{row.get("dst_port","?")}'
        ))
    db.commit()

    return {"analysis": result, "risk": risk}

@router.get("/{case_id}/summary")
def summary(case_id: int, db: Session = Depends(get_db)):
    case = db.get(Case, case_id)
    if not case:
        raise HTTPException(404, "Case not found")
    scores = [f.score for f in case.findings]
    return {
        "case_id": case_id,
        "risk_score": max(scores) if scores else 0,
        "finding_count": len(case.findings),
        "evidence_count": len(case.evidence),
        "timeline_count": len(case.timeline)
    }
