from pathlib import Path
from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Case, Evidence, TimelineEvent
from ..forensics.hashing import hash_file
from ..forensics.metadata import basic_metadata

router = APIRouter()
BASE_DIR = Path(__file__).resolve().parent.parent.parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

@router.post("/file")
async def upload_file(
    case_id: int = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    case = db.get(Case, case_id)
    if not case:
        raise HTTPException(404, "Case not found")

    safe_name = Path(file.filename or "evidence.bin").name
    destination = UPLOAD_DIR / f"{case_id}_{safe_name}"
    data = await file.read()
    destination.write_bytes(data)

    hashes = hash_file(destination)
    meta = basic_metadata(destination)

    evidence = Evidence(
        case_id=case_id,
        filename=safe_name,
        evidence_type="file",
        stored_path=str(destination),
        size=len(data),
        sha256=hashes["sha256"],
        md5=hashes["md5"]
    )
    db.add(evidence)
    db.add(TimelineEvent(
        case_id=case_id,
        event_time=meta["modified"],
        source="File Forensics",
        description=f"Evidence file uploaded and hashed: {safe_name}"
    ))
    db.commit()
    db.refresh(evidence)

    return {
        "id": evidence.id,
        "filename": safe_name,
        "size": len(data),
        "hashes": hashes,
        "metadata": meta
    }
