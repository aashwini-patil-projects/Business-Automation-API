from app.celery import celery_app
from app.database import SessionLocal
from app.models import Job, JobStatus
from app.services import CSVService, EmailService, DataCleaner, Analytics, Reporter, Emailer
import pandas as pd
import os
import json
from datetime import datetime
from pathlib import Path

UPLOAD_DIR = "uploads"
REPORT_DIR = "reports"

@celery_app.task(bind=True, name="process_csv")
def process_csv_task(self, job_id: str, file_path: str, recipient_email: str = None):
    """Background task to process CSV file"""
    db = SessionLocal()
    job = None
    
    try:
        print(f"Starting task for job {job_id}")
        print(f"File path: {file_path}")
        
        # Update job status to processing
        job = db.query(Job).filter(Job.id == job_id).first()
        if not job:
            raise Exception(f"Job {job_id} not found")
        
        job.status = JobStatus.PROCESSING
        db.commit()
        print(f"Job status updated to PROCESSING")
        
        # Read CSV file with encoding detection
        try:
            df = pd.read_csv(file_path, encoding='utf-8')
        except UnicodeDecodeError:
            try:
                df = pd.read_csv(file_path, encoding='latin-1')
            except:
                df = pd.read_csv(file_path, encoding='iso-8859-1')
        
        print(f"CSV loaded successfully with {len(df)} rows")
        
        # Clean data using DataCleaner service
        cleaned_df, cleaning_stats = DataCleaner.clean_data(df)
        
        # Generate analytics using Analytics service
        analytics = Analytics.generate_analytics(cleaned_df)
        
        # Create reports directory
        Path(REPORT_DIR).mkdir(parents=True, exist_ok=True)
        
        # Generate Excel report using Reporter service
        excel_report_path = Reporter.generate_excel_report(
            cleaned_df=cleaned_df,
            analytics=analytics,
            cleaning_stats=cleaning_stats,
            job_id=job_id,
            output_dir=REPORT_DIR
        )
        
        # Save analytics as JSON
        analytics_filename = f"{job_id}_analytics.json"
        analytics_path = os.path.join(REPORT_DIR, analytics_filename)
        with open(analytics_path, 'w') as f:
            json.dump(analytics, f, indent=2)
        
        # Generate text report
        report_filename = f"{job_id}_report.txt"
        report_path = os.path.join(REPORT_DIR, report_filename)
        
        with open(report_path, 'w') as f:
            f.write("=== DATA PROCESSING REPORT ===\n\n")
            f.write("--- Cleaning Statistics ---\n")
            f.write(f"Original Rows: {cleaning_stats['original_rows']}\n")
            f.write(f"Empty Rows Removed: {cleaning_stats['empty_rows_removed']}\n")
            f.write(f"Duplicates Removed: {cleaning_stats['duplicates_removed']}\n")
            f.write(f"Cleaned Rows: {cleaning_stats['cleaned_rows']}\n")
            f.write(f"Total Columns: {cleaning_stats['original_columns']}\n\n")
            
            # Add analytics summary
            f.write(Analytics.generate_summary_text(analytics))
            
            f.write("\n\n=== CLEANED DATA (First 10 rows) ===\n")
            f.write(cleaned_df.head(10).to_string())
        
        # Save cleaned CSV
        csv_path = os.path.join(REPORT_DIR, f"{job_id}_cleaned.csv")
        cleaned_df.to_csv(csv_path, index=False)
        
        # Update job status to completed
        job.status = JobStatus.COMPLETED
        job.report_path = excel_report_path  # Store Excel report path
        db.commit()
        
        # Send email notification if recipient provided
        if recipient_email:
            print(f"Attempting to send email to: {recipient_email}")
            try:
                emailer = Emailer()
                print(f"Emailer initialized with SMTP: {emailer.smtp_host}:{emailer.smtp_port}")
                base_url = os.getenv("BASE_URL", "http://localhost:8000")
                filename = os.path.basename(excel_report_path)
                download_link = f"{base_url}/jobs/{job_id}/download/{filename}"
                
                print(f"Sending completion email with download link: {download_link}")
                result = emailer.send_completion_email(
                    to_email=recipient_email,
                    job_id=job_id,
                    filename=job.filename,
                    cleaning_stats=cleaning_stats,
                    analytics_summary={
                        'total_columns': analytics['column_summary']['total_columns']
                    },
                    download_link=download_link,
                    attach_report=False  # Set to True to attach file
                )
                print(f"Email send result: {result}")
            except Exception as email_error:
                print(f"Failed to send email: {str(email_error)}")
                import traceback
                traceback.print_exc()
                # Don't fail the job if email fails
        
        return {
            "job_id": job_id,
            "status": "completed",
            "cleaning_stats": cleaning_stats,
            "analytics_summary": {
                "total_rows": analytics['total_rows'],
                "total_columns": analytics['column_summary']['total_columns']
            },
            "excel_report_path": excel_report_path,
            "text_report_path": report_path,
            "analytics_path": analytics_path,
            "cleaned_csv_path": csv_path
        }
        
    except Exception as e:
        # Update job status to failed
        print(f"Task failed with error: {str(e)}")
        import traceback
        traceback.print_exc()
        
        if job:
            job.status = JobStatus.FAILED
            db.commit()
            
            # Send failure email if recipient provided
            if recipient_email:
                try:
                    emailer = Emailer()
                    emailer.send_failure_email(
                        to_email=recipient_email,
                        job_id=job_id,
                        filename=job.filename,
                        error_message=str(e)
                    )
                except:
                    pass
        
        raise self.retry(exc=e, countdown=60, max_retries=3)
        
    finally:
        db.close()
