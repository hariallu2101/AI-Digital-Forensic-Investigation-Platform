from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Case, Finding, TimelineEvent

router = APIRouter()

@router.post("")
def create_case(payload: dict, db: Session = Depends(get_db)):
    case = Case(
        case_name=payload.get("case_name", "Untitled Case"),
        investigator=payload.get("investigator", "Investigator"),
        description=payload.get("description", "")
    )
    db.add(case)
    db.commit()
    db.refresh(case)
    return {"id": case.id, "case_name": case.case_name}

@router.get("")
def list_cases(db: Session = Depends(get_db)):
    cases = db.query(Case).order_by(Case.id.desc()).all()
    return [
        {
            "id": c.id,
            "case_name": c.case_name,
            "investigator": c.investigator,
            "description": c.description,
            "created_at": c.created_at.isoformat()
        } for c in cases
    ]

@router.get("/{case_id}")
def get_case(case_id: int, db: Session = Depends(get_db)):
    case = db.get(Case, case_id)
    if not case:
        raise HTTPException(404, "Case not found")
    return {
        "id": case.id,
        "case_name": case.case_name,
        "investigator": case.investigator,
        "description": case.description,
        "created_at": case.created_at.isoformat(),
        "evidence": [
            {"id": e.id, "filename": e.filename, "type": e.evidence_type,
             "size": e.size, "sha256": e.sha256, "md5": e.md5}
            for e in case.evidence
        ],
        "findings": [
            {"id": f.id, "source": f.source, "severity": f.severity,
             "score": f.score, "title": f.title, "details": f.details}
            for f in case.findings
        ],
        "timeline": [
            {"id": t.id, "event_time": t.event_time, "source": t.source,
             "description": t.description}
            for t in case.timeline
        ]
    }
