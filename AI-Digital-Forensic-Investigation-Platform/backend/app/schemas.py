from pydantic import BaseModel, Field

class CaseCreate(BaseModel):
    case_name: str = Field(min_length=1, max_length=200)
    investigator: str = "Investigator"
    description: str = ""

class CaseOut(BaseModel):
    id: int
    case_name: str
    investigator: str
    description: str
    created_at: str

class FindingOut(BaseModel):
    id: int
    source: str
    severity: str
    score: int
    title: str
    details: str

class TimelineOut(BaseModel):
    id: int
    event_time: str
    source: str
    description: str
