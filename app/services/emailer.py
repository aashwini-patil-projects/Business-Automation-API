import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
from typing import Dict, Any, Optional
from dotenv import load_dotenv

load_dotenv()

class Emailer:
    """Service for sending email notifications"""
    
    def __init__(self):
        self.smtp_host = os.getenv("SMTP_HOST")
        self.smtp_port = int(os.getenv("SMTP_PORT", 587))
        self.smtp_user = os.getenv("SMTP_USER")
        self.smtp_password = os.getenv("SMTP_PASSWORD")
        self.smtp_from = os.getenv("SMTP_FROM")
    
    def send_completion_email(
        self,
        to_email: str,
        job_id: str,
        filename: str,
        cleaning_stats: Dict[str, Any],
        analytics_summary: Dict[str, Any],
        download_link: str,
        attach_report: bool = False,
        report_path: Optional[str] = None
    ) -> bool:
        """
        Send job completion email with summary and download link
        
        Args:
            to_email: Recipient email address
            job_id: Job ID
            filename: Original filename
            cleaning_stats: Cleaning statistics dictionary
            analytics_summary: Analytics summary dictionary
            download_link: URL to download report
            attach_report: Whether to attach report file
            report_path: Path to report file (if attaching)
            
        Returns:
            True if email sent successfully, False otherwise
        """
        try:
            # Create message
            msg = MIMEMultipart('alternative')
            msg['From'] = self.smtp_from
            msg['To'] = to_email
            msg['Subject'] = f"✅ CSV Processing Complete - {filename}"
            
            # Create email body
            html_body = self._create_html_body(
                job_id=job_id,
                filename=filename,
                cleaning_stats=cleaning_stats,
                analytics_summary=analytics_summary,
                download_link=download_link
            )
            
            text_body = self._create_text_body(
                job_id=job_id,
                filename=filename,
                cleaning_stats=cleaning_stats,
                analytics_summary=analytics_summary,
                download_link=download_link
            )
            
            # Attach both plain text and HTML versions
            part1 = MIMEText(text_body, 'plain')
            part2 = MIMEText(html_body, 'html')
            msg.attach(part1)
            msg.attach(part2)
            
            # Attach report file if requested
            if attach_report and report_path and os.path.exists(report_path):
                with open(report_path, 'rb') as f:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(f.read())
                    encoders.encode_base64(part)
                    part.add_header(
                        'Content-Disposition',
                        f'attachment; filename={os.path.basename(report_path)}'
                    )
                    msg.attach(part)
            
            # Send email
            with smtplib.SMTP(self.smtp_host, self.smtp_port) as server:
                server.starttls()
                server.login(self.smtp_user, self.smtp_password)
                server.send_message(msg)
            
            return True
            
        except Exception as e:
            print(f"Failed to send email: {str(e)}")
            return False
    
    def _create_html_body(
        self,
        job_id: str,
        filename: str,
        cleaning_stats: Dict,
        analytics_summary: Dict,
        download_link: str
    ) -> str:
        """Create HTML email body"""
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
                .header {{ background-color: #4CAF50; color: white; padding: 20px; text-align: center; border-radius: 5px; }}
                .content {{ background-color: #f9f9f9; padding: 20px; margin-top: 20px; border-radius: 5px; }}
                .stats {{ background-color: white; padding: 15px; margin: 10px 0; border-left: 4px solid #4CAF50; }}
                .stat-item {{ margin: 8px 0; }}
                .stat-label {{ font-weight: bold; color: #555; }}
                .stat-value {{ color: #4CAF50; font-weight: bold; }}
                .button {{ 
                    display: inline-block; 
                    padding: 12px 30px; 
                    background-color: #4CAF50; 
                    color: white; 
                    text-decoration: none; 
                    border-radius: 5px; 
                    margin-top: 20px;
                }}
                .button:hover {{ background-color: #45a049; }}
                .footer {{ text-align: center; margin-top: 30px; color: #777; font-size: 12px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>✅ Processing Complete!</h1>
                </div>
                
                <div class="content">
                    <h2>Job Details</h2>
                    <p><strong>Job ID:</strong> {job_id}</p>
                    <p><strong>File:</strong> {filename}</p>
                    
                    <div class="stats">
                        <h3>📊 Processing Summary</h3>
                        <div class="stat-item">
                            <span class="stat-label">Original Rows:</span>
                            <span class="stat-value">{cleaning_stats.get('original_rows', 0):,}</span>
                        </div>
                        <div class="stat-item">
                            <span class="stat-label">Empty Rows Removed:</span>
                            <span class="stat-value">{cleaning_stats.get('empty_rows_removed', 0):,}</span>
                        </div>
                        <div class="stat-item">
                            <span class="stat-label">Duplicates Removed:</span>
                            <span class="stat-value">{cleaning_stats.get('duplicates_removed', 0):,}</span>
                        </div>
                        <div class="stat-item">
                            <span class="stat-label">Final Rows:</span>
                            <span class="stat-value">{cleaning_stats.get('cleaned_rows', 0):,}</span>
                        </div>
                    </div>
                    
                    <div class="stats">
                        <h3>📈 Analytics Summary</h3>
                        <div class="stat-item">
                            <span class="stat-label">Total Columns:</span>
                            <span class="stat-value">{analytics_summary.get('total_columns', 0)}</span>
                        </div>
                        <div class="stat-item">
                            <span class="stat-label">Data Quality:</span>
                            <span class="stat-value">Cleaned & Validated ✓</span>
                        </div>
                    </div>
                    
                    <div style="text-align: center;">
                        <a href="{download_link}" class="button">📥 Download Report</a>
                    </div>
                </div>
                
                <div class="footer">
                    <p>This is an automated message from Business Automation API</p>
                    <p>Please do not reply to this email</p>
                </div>
            </div>
        </body>
        </html>
        """
        return html
    
    def _create_text_body(
        self,
        job_id: str,
        filename: str,
        cleaning_stats: Dict,
        analytics_summary: Dict,
        download_link: str
    ) -> str:
        """Create plain text email body"""
        text = f"""
CSV Processing Complete!

Job Details:
-----------
Job ID: {job_id}
File: {filename}

Processing Summary:
------------------
Original Rows: {cleaning_stats.get('original_rows', 0):,}
Empty Rows Removed: {cleaning_stats.get('empty_rows_removed', 0):,}
Duplicates Removed: {cleaning_stats.get('duplicates_removed', 0):,}
Final Rows: {cleaning_stats.get('cleaned_rows', 0):,}

Analytics Summary:
-----------------
Total Columns: {analytics_summary.get('total_columns', 0)}
Data Quality: Cleaned & Validated

Download Your Report:
--------------------
{download_link}

---
This is an automated message from Business Automation API
Please do not reply to this email
        """
        return text.strip()
    
    def send_failure_email(
        self,
        to_email: str,
        job_id: str,
        filename: str,
        error_message: str
    ) -> bool:
        """Send job failure notification email"""
        try:
            msg = MIMEMultipart()
            msg['From'] = self.smtp_from
            msg['To'] = to_email
            msg['Subject'] = f"❌ CSV Processing Failed - {filename}"
            
            body = f"""
CSV Processing Failed

Job Details:
-----------
Job ID: {job_id}
File: {filename}

Error:
------
{error_message}

Please check your file and try again. If the problem persists, contact support.

---
This is an automated message from Business Automation API
            """
            
            msg.attach(MIMEText(body, 'plain'))
            
            with smtplib.SMTP(self.smtp_host, self.smtp_port) as server:
                server.starttls()
                server.login(self.smtp_user, self.smtp_password)
                server.send_message(msg)
            
            return True
            
        except Exception as e:
            print(f"Failed to send failure email: {str(e)}")
            return False
