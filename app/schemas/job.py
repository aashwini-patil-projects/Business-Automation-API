from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class JobResponse(BaseModel):
    id: str
    filename: str
    status: str
    report_path: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    report_download_link: Optional[str] = None

    class Config:
        from_attributes = True

class JobListResponse(BaseModel):
    jobs: list[JobResponse]
    total: int
