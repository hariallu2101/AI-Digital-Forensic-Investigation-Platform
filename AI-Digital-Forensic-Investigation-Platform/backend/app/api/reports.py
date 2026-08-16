from pathlib import Path
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Case
from ..reports.pdf_generator import create_case_report

router = APIRouter()
BASE_DIR = Path(__file__).resolve().parent.parent.parent
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(exist_ok=True)

@router.get("/{case_id}/pdf")
def report(case_id: int, db: Session = Depends(get_db)):
    case = db.get(Case, case_id)
    if not case:
        raise HTTPException(404, "Case not found")
    output = REPORT_DIR / f"case_{case_id}_report.pdf"
    create_case_report(case, output)
    return FileResponse(output, media_type="application/pdf", filename=output.name)
