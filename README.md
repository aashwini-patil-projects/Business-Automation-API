# 🚀 Business Automation API

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-green.svg)
![React](https://img.shields.io/badge/React-19.2.4-blue.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**Automated CSV processing with data cleaning, analytics, and reporting**

[Features](#-features) • [Demo](#-demo) • [Installation](#-installation) • [Usage](#-usage) • [API Docs](#-api-documentation)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Architecture](#-architecture)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Running the Application](#-running-the-application)
- [Usage](#-usage)
- [API Documentation](#-api-documentation)
- [Project Structure](#-project-structure)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 Overview

Business Automation API is a full-stack application that automates CSV data processing workflows. Upload your CSV files and get:

- ✨ **Automated data cleaning** (remove nulls, duplicates, empty rows)
- 📊 **Comprehensive analytics** (statistics, summaries, insights)
- 📄 **Professional reports** (Excel, JSON, TXT formats)
- 📧 **Email notifications** (get notified when processing completes)
- 🔄 **Async processing** (background tasks with Celery + Redis)
- 📈 **Job tracking** (monitor processing status in real-time)

Perfect for data analysts, business users, and anyone who needs to process CSV files regularly!

---

## ✨ Features

### Core Features
- 📤 **CSV Upload** - Drag & drop or browse to upload CSV files (up to 10MB)
- 🧹 **Data Cleaning** - Automatically removes empty rows, duplicates, and handles missing data
- 📊 **Analytics Generation** - Statistical analysis, column summaries, data type detection
- 📑 **Multi-Format Reports** - Excel (.xlsx), JSON, TXT, and cleaned CSV outputs
- 📧 **Email Notifications** - Optional email alerts with download links
- 🔍 **Job Status Tracking** - Real-time status updates (pending → processing → completed)
- 💾 **Database Logging** - All jobs logged in MySQL database
- ⚡ **Async Processing** - Non-blocking background tasks with Celery

### Technical Features
- 🔐 **Secure File Handling** - File validation, size limits, type checking
- 🎨 **Modern UI** - React frontend with Tailwind CSS
- 📚 **Interactive API Docs** - Swagger UI and ReDoc
- 🐳 **Docker Support** - Easy deployment with Docker
- 🔄 **Auto-Retry** - Failed tasks automatically retry
- 📝 **Comprehensive Logging** - Detailed logs for debugging

---

## 🛠 Tech Stack

### Backend
- **FastAPI** - Modern, fast web framework for building APIs
- **SQLAlchemy** - SQL toolkit and ORM
- **MySQL** - Relational database
- **Pandas** - Data manipulation and analysis
- **Celery** - Distributed task queue
- **Redis** - Message broker and result backend
- **Python-dotenv** - Environment variable management

### Frontend
- **React** - UI library
- **Vite** - Build tool and dev server
- **Tailwind CSS** - Utility-first CSS framework
- **Axios** - HTTP client
- **React Router** - Client-side routing
- **Lucide React** - Icon library

---

## 🏗 Architecture

```
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│   React     │─────▶│   FastAPI    │─────▶│   MySQL     │
│  Frontend   │      │   Backend    │      │  Database   │
└─────────────┘      └──────────────┘      └─────────────┘
                            │
                            ▼
                     ┌──────────────┐
                     │    Redis     │
                     │   Message    │
                     │    Broker    │
                     └──────────────┘
                            │
                            ▼
                     ┌──────────────┐      ┌─────────────┐
                     │    Celery    │─────▶│    SMTP     │
                     │    Worker    │      │   Server    │
                     └──────────────┘      └─────────────┘
```

**Workflow:**
1. User uploads CSV via React frontend
2. FastAPI creates job record in MySQL
3. Celery task triggered via Redis
4. Worker processes CSV (clean, analyze, report)
5. Email notification sent (optional)
6. User downloads report

---

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** - [Download](https://www.python.org/downloads/)
- **Node.js 16+** - [Download](https://nodejs.org/)
- **MySQL 8.0+** - [Download](https://dev.mysql.com/downloads/)
- **Redis** - [Download](https://redis.io/download) or use Docker
- **Git** - [Download](https://git-scm.com/downloads)

### Optional
- **Docker** - For running Redis easily
- **Gmail Account** - For email notifications (with app password)

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/business-automation-api.git
cd business-automation-api
```

### 2. Backend Setup

#### Install Python Dependencies

```bash
pip install -r requirements.txt
```

#### Setup MySQL Database

```sql
-- Login to MySQL
mysql -u root -p

-- Create database
CREATE DATABASE business_automation_db;

-- Create user (optional)
CREATE USER 'automation_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON business_automation_db.* TO 'automation_user'@'localhost';
FLUSH PRIVILEGES;
```

#### Initialize Database Tables

```bash
python init_db.py
```

### 3. Frontend Setup

```bash
cd frontend
npm install
cd ..
```

### 4. Redis Setup

**Option A: Using Docker (Recommended)**
```bash
docker run -d -p 6379:6379 redis:alpine
```

**Option B: Install Locally**
- Windows: [Download Redis for Windows](https://github.com/microsoftarchive/redis/releases)
- Linux: `sudo apt-get install redis-server`
- macOS: `brew install redis`

---

## ⚙️ Configuration

### 1. Create Environment File

```bash
cp .env.example .env
```

### 2. Edit `.env` File

```env
# Database Configuration
DATABASE_URL=mysql+pymysql://root:your_password@localhost:3306/business_automation_db

# Redis Configuration
REDIS_URL=redis://localhost:6379/0

# SMTP Configuration (for email notifications)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_FROM=your-email@gmail.com

# Application URL (should match your API port)
BASE_URL=http://localhost:8001
```

### 3. Gmail App Password Setup (for email notifications)

1. Enable 2-factor authentication on your Google account
2. Go to [Google App Passwords](https://myaccount.google.com/apppasswords)
3. Generate a new app password for "Mail"
4. Copy the 16-character password
5. Paste it in `.env` as `SMTP_PASSWORD`

### 4. Frontend Configuration

Create `frontend/.env`:

```env
VITE_API_URL=http://localhost:8001
```

---

## 🏃 Running the Application

You need **3 terminals** running simultaneously:

### Terminal 1: Start Redis

```bash
# Using Docker
docker run -d -p 6379:6379 redis:alpine

# Or if installed locally
redis-server
```

### Terminal 2: Start Celery Worker

```bash
# Windows
run_celery.bat

# Linux/Mac
celery -A app.celery worker --loglevel=info
```

**⚠️ IMPORTANT:** Keep this terminal running! Without Celery worker, background tasks (including email notifications) won't execute.

### Terminal 3: Start FastAPI Backend

```bash
# Windows
run_api.bat

# Or manually
uvicorn app.main:app --host 127.0.0.1 --port 8001 --reload
```

### Terminal 4: Start React Frontend (Optional)

```bash
cd frontend
npm run dev
```

Frontend will be available at: `http://localhost:5173`

---

## 📖 Usage

### Option 1: Using Frontend (Recommended)

1. Open browser: `http://localhost:5173`
2. Drag & drop or browse to select CSV file
3. (Optional) Enter your email for notifications
4. Click "Process CSV"
5. View job status and download report when complete

### Option 2: Using API Directly

#### Upload CSV

```bash
curl -X POST "http://localhost:8001/jobs/upload" \
  -F "file=@your_file.csv" \
  -F "email=your@email.com"
```

#### Check Job Status

```bash
curl "http://localhost:8001/jobs/{job_id}"
```

#### Download Report

```bash
curl "http://localhost:8001/jobs/{job_id}/download/{filename}" -O
```

### Option 3: Using Swagger UI

1. Open: `http://localhost:8001/docs`
2. Try out the endpoints interactively

---

## 📚 API Documentation

### Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/jobs/upload` | Upload CSV file and create job |
| `GET` | `/jobs/{job_id}` | Get job status and details |
| `GET` | `/jobs` | List all jobs (with pagination) |
| `GET` | `/jobs/{job_id}/download/{filename}` | Download report file |
| `GET` | `/health` | Health check endpoint |

### Upload CSV

**Request:**
```http
POST /jobs/upload
Content-Type: multipart/form-data

file: <csv_file>
email: user@example.com (optional)
```

**Response:**
```json
{
  "id": "uuid",
  "filename": "data.csv",
  "status": "pending",
  "created_at": "2024-01-01T12:00:00",
  "updated_at": "2024-01-01T12:00:00"
}
```

### Get Job Status

**Request:**
```http
GET /jobs/{job_id}
```

**Response:**
```json
{
  "id": "uuid",
  "filename": "data.csv",
  "status": "completed",
  "report_path": "reports/uuid_report.xlsx",
  "report_download_link": "/jobs/uuid/download/uuid_report.xlsx",
  "created_at": "2024-01-01T12:00:00",
  "updated_at": "2024-01-01T12:00:05"
}
```

### Job Statuses

- `pending` - Job created, waiting for processing
- `processing` - Currently being processed
- `completed` - Processing finished successfully
- `failed` - Processing failed (check logs)

---

## 📁 Project Structure

```
business-automation-api/
├── app/
│   ├── models/              # Database models
│   │   ├── __init__.py
│   │   └── job.py          # Job model
│   ├── routes/              # API endpoints
│   │   ├── __init__.py
│   │   └── jobs.py         # Job routes
│   ├── schemas/             # Pydantic schemas
│   │   ├── __init__.py
│   │   └── job.py          # Job schemas
│   ├── services/            # Business logic
│   │   ├── __init__.py
│   │   ├── analytics.py    # Analytics generation
│   │   ├── cleaner.py      # Data cleaning
│   │   ├── csv_service.py  # CSV operations
│   │   ├── emailer.py      # Email notifications
│   │   └── reporter.py     # Report generation
│   ├── __init__.py
│   ├── celery.py           # Celery configuration
│   ├── database.py         # Database setup
│   ├── main.py             # FastAPI app
│   └── tasks.py            # Celery tasks
├── frontend/
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── pages/          # Page components
│   │   ├── services/       # API services
│   │   ├── App.jsx         # Main app component
│   │   └── main.jsx        # Entry point
│   ├── public/             # Static assets
│   ├── package.json
│   └── vite.config.js
├── reports/                # Generated reports
├── uploads/                # Uploaded CSV files
├── .env                    # Environment variables
├── .env.example            # Example environment file
├── requirements.txt        # Python dependencies
├── init_db.py             # Database initialization
├── diagnose_email.py      # Email diagnostic tool
├── test_email.py          # Email testing script
├── run_api.bat            # Start API (Windows)
├── run_celery.bat         # Start Celery (Windows)
└── README.md              # This file
```

---

## 🔧 Troubleshooting

### Common Issues

#### 1. Email Notifications Not Working

**Problem:** Not receiving emails after CSV upload

**Solution:**
- ✅ Make sure Celery worker is running (`run_celery.bat`)
- ✅ Enter email address in the upload form
- ✅ Check Gmail app password is correct in `.env`
- ✅ Run diagnostic: `python diagnose_email.py`

#### 2. Celery Worker Won't Start

**Problem:** `ERROR: No module named 'app'`

**Solution:**
```bash
# Make sure you're in the project root directory
cd business-automation-api
run_celery.bat
```

#### 3. Redis Connection Error

**Problem:** `redis.exceptions.ConnectionError`

**Solution:**
```bash
# Start Redis
docker run -d -p 6379:6379 redis:alpine

# Or check if Redis is running
redis-cli ping
# Should return: PONG
```

#### 4. Database Connection Error

**Problem:** `Can't connect to MySQL server`

**Solution:**
- Check MySQL is running
- Verify credentials in `.env`
- Ensure database exists: `CREATE DATABASE business_automation_db;`

#### 5. Frontend Can't Connect to Backend

**Problem:** Network errors in browser console

**Solution:**
- Check backend is running on port 8001
- Verify `VITE_API_URL=http://localhost:8001` in `frontend/.env`
- Check CORS settings in `app/main.py`

### Diagnostic Tools

#### Check Email Configuration
```bash
python diagnose_email.py
```

#### Test Email Sending
```bash
python test_email.py
```

#### Check System Status
```bash
python startup_check.bat
```

### Logs

- **Celery logs:** Check Terminal 2 (where Celery is running)
- **API logs:** Check Terminal 3 (where FastAPI is running)
- **Frontend logs:** Browser console (F12)

---

## 🧪 Testing

### Test CSV Upload

```bash
# Create a test CSV
echo "name,age,city\nJohn,30,NYC\nJane,25,LA" > test.csv

# Upload via curl
curl -X POST "http://localhost:8001/jobs/upload" \
  -F "file=@test.csv" \
  -F "email=your@email.com"
```

### Test Email System

```bash
python test_email.py
```

### Run Diagnostics

```bash
python diagnose_email.py
```

---

## 🎨 Screenshots

### Upload Page
![Upload Page](https://via.placeholder.com/800x400?text=Upload+CSV+Page)

### Job Status
![Job Status](https://via.placeholder.com/800x400?text=Job+Status+Page)

### Email Notification
![Email](https://via.placeholder.com/800x400?text=Email+Notification)

---

## 🚢 Deployment

### Docker Deployment (Coming Soon)

```bash
docker-compose up -d
```

### Production Considerations

- Use production-grade WSGI server (Gunicorn)
- Set up reverse proxy (Nginx)
- Use environment-specific `.env` files
- Enable HTTPS/SSL
- Set up monitoring and logging
- Configure backup for database
- Use managed Redis (AWS ElastiCache, Redis Cloud)

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 for Python code
- Use ESLint for JavaScript/React code
- Write descriptive commit messages
- Add tests for new features
- Update documentation

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👥 Authors

- **Your Name** - *Initial work* - [YourGitHub](https://github.com/yourusername)

---

## 🙏 Acknowledgments

- FastAPI for the amazing web framework
- Celery for distributed task processing
- React team for the UI library
- All contributors and users

---

## 📞 Support

- 📧 Email: your-email@example.com
- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/business-automation-api/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/yourusername/business-automation-api/discussions)

---

## 🗺 Roadmap

- [ ] Docker Compose setup
- [ ] User authentication
- [ ] Multiple file format support (Excel, JSON)
- [ ] Advanced analytics (charts, graphs)
- [ ] Scheduled jobs
- [ ] API rate limiting
- [ ] Webhook notifications
- [ ] Cloud storage integration (S3, GCS)

---

<div align="center">

**⭐ Star this repo if you find it helpful!**

Made with ❤️ by [Your Name]

</div>
