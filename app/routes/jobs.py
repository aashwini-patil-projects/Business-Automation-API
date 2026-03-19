from fastapi import APIRouter, UploadFile, File, Depends, HTTPException, status
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.database import get_db
from app.models import Job, JobStatus
from app.schemas import JobResponse, JobListResponse
from app.tasks import process_csv_task
import os
import shutil
from pathlib import Path

router = APIRouter(prefix="/jobs", tags=["jobs"])

UPLOAD_DIR = "uploads"
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

@router.post("/upload", response_model=JobResponse, status_code=status.HTTP_201_CREATED)
async def upload_csv(
    file: UploadFile = File(...),
    email: str = None,
    db: Session = Depends(get_db)
):
    """Upload CSV file and create processing job"""
    
    # Validate file extension
    if not file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Filename is required"
        )
    
    if not file.filename.lower().endswith('.csv'):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only CSV files are allowed"
        )
    
    # Validate file size
    file.file.seek(0, 2)
    file_size = file.file.tell()
    file.file.seek(0)
    
    if file_size == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File is empty"
        )
    
    if file_size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File size exceeds maximum limit of {MAX_FILE_SIZE / (1024*1024)}MB"
        )
    
    try:
        # Create job entry
        job = Job(filename=file.filename, status=JobStatus.PENDING)
        db.add(job)
        db.commit()
        db.refresh(job)
        
        # Create uploads directory
        Path(UPLOAD_DIR).mkdir(parents=True, exist_ok=True)
        
        # Save file
        file_path = os.path.join(UPLOAD_DIR, f"{job.id}_{file.filename}")
        
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Trigger Celery background task with optional email
        process_csv_task.delay(job.id, file_path, email)
        
        return job
        
    except SQLAlchemyError as e:
        db.rollback()
        print(f"Database error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database error: {str(e)}"
        )
    except IOError as e:
        db.rollback()
        # Delete job if file save fails
        if job:
            db.delete(job)
            db.commit()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to save uploaded file"
        )
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred"
        )
    finally:
        file.file.close()

@router.get("/{job_id}", response_model=JobResponse)
def get_job(job_id: str, db: Session = Depends(get_db)):
    """Get job status and details by ID"""
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Job with id {job_id} not found"
        )
    
    # Create response with download link if completed
    job_response = JobResponse(
        id=job.id,
        filename=job.filename,
        status=job.status.value,
        report_path=job.report_path,
        created_at=job.created_at,
        updated_at=job.updated_at,
        report_download_link=None
    )
    
    # Add download link if job is completed and report exists
    if job.status == JobStatus.COMPLETED and job.report_path:
        if os.path.exists(job.report_path):
            # Generate download URL
            filename = os.path.basename(job.report_path)
            job_response.report_download_link = f"/jobs/{job_id}/download/{filename}"
    
    return job_response

@router.get("/", response_model=JobListResponse)
def list_jobs(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    """List all jobs with pagination"""
    if limit > 100:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Limit cannot exceed 100"
        )
    
    jobs = db.query(Job).order_by(Job.created_at.desc()).offset(skip).limit(limit).all()
    total = db.query(Job).count()
    return {"jobs": jobs, "total": total}

@router.get("/{job_id}/download/{filename}")
def download_report(job_id: str, filename: str, db: Session = Depends(get_db)):
    """Download report file for completed job"""
    # Verify job exists
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Job with id {job_id} not found"
        )
    
    # Check if job is completed
    if job.status != JobStatus.COMPLETED:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Job is not completed yet. Current status: {job.status.value}"
        )
    
    # Check if report exists
    if not job.report_path or not os.path.exists(job.report_path):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Report file not found"
        )
    
    # Verify filename matches
    if os.path.basename(job.report_path) != filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid filename"
        )
    
    # Return file for download
    return FileResponse(
        path=job.report_path,
        filename=filename,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
