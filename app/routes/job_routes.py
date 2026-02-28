from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.job_schema import JobCreate, JobResponse
from app.services import job_service

router = APIRouter(prefix="/jobs", tags=["Jobs"])

@router.post("/", response_model=JobResponse)
def create_new_job(job: JobCreate, db: Session = Depends(get_db)):
    return job_service.create_job(db, job)

@router.get("/", response_model=list[JobResponse])
def list_jobs(db: Session = Depends(get_db)):
    return job_service.get_jobs(db)

@router.get("/{job_id}", response_model=JobResponse)
def get_job(job_id: int, db: Session = Depends(get_db)):
    job = job_service.get_job_by_id(db, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

@router.delete("/{job_id}")
def delete_job(job_id: int, db: Session = Depends(get_db)):
    job = job_service.delete_job(db, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return {"message": "Job deleted"}