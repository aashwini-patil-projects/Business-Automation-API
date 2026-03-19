# 🚀 Business Automation Full-Stack Application

A complete full-stack web application for automated CSV processing with data cleaning, analytics, and reporting.

## 📋 Features

### Backend (FastAPI)
- ✅ CSV file upload with validation
- ✅ Async processing with Celery + Redis
- ✅ Data cleaning (remove duplicates, empty rows)
- ✅ Analytics generation (statistics, insights)
- ✅ Excel report generation
- ✅ Email notifications (SMTP)
- ✅ Job status tracking (MySQL)
- ✅ RESTful API with Swagger docs

### Frontend (React)
- ✅ Modern, responsive UI with Tailwind CSS
- ✅ Drag & drop file upload
- ✅ Real-time job status tracking
- ✅ Job dashboard with all uploads
- ✅ One-click report download
- ✅ Email notification option
- ✅ Beautiful animations and transitions

## 🛠️ Tech Stack

**Backend:**
- FastAPI
- SQLAlchemy + MySQL
- Celery + Redis
- Pandas + OpenPyXL
- SMTP Email

**Frontend:**
- React 18
- Vite
- React Router
- Axios
- Tailwind CSS
- Lucide Icons

## 📦 Installation

### Prerequisites
- Python 3.8+
- Node.js 16+
- MySQL
- Redis

### Backend Setup

1. **Install Python dependencies**
```bash
cd business-automation-api
pip install -r requirements.txt
```

2. **Configure environment variables**
```bash
# Create .env file
DATABASE_URL=mysql+pymysql://user:password@localhost:3306/automation_db
REDIS_URL=redis://localhost:6379/0
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_FROM=your-email@gmail.com
BASE_URL=http://localhost:8000
```

3. **Start Redis**
```bash
docker run -d -p 6379:6379 redis:alpine
```

4. **Start Celery worker** (Terminal 1)
```bash
run_celery.bat
# or on Linux/Mac: celery -A app.celery worker --loglevel=info
```

5. **Start FastAPI server** (Terminal 2)
```bash
uvicorn app.main:app --reload
```

Backend will run on: http://localhost:8000

### Frontend Setup

1. **Install Node dependencies**
```bash
cd frontend
npm install
```

2. **Start development server**
```bash
npm run dev
```

Frontend will run on: http://localhost:5173

## 🎯 Usage

1. **Open browser**: http://localhost:5173
2. **Upload CSV**: Drag & drop or click to browse
3. **Add email** (optional): Get notified when complete
4. **Track progress**: Real-time status updates
5. **Download report**: Excel file with analytics

## 📡 API Endpoints

- `POST /jobs/upload` - Upload CSV file
- `GET /jobs/{job_id}` - Get job status
- `GET /jobs` - List all jobs
- `GET /jobs/{job_id}/download/{filename}` - Download report
- `GET /docs` - Swagger API documentation

## 📊 What Gets Generated

For each CSV upload:
1. **Excel Report** (`{job_id}_report.xlsx`)
   - Cleaned Data sheet
   - Summary sheet
   - Column Details
   - Numeric Statistics
   - Categorical Analysis

2. **JSON Analytics** (`{job_id}_analytics.json`)
3. **Text Report** (`{job_id}_report.txt`)
4. **Cleaned CSV** (`{job_id}_cleaned.csv`)

## 🎨 Screenshots

### Upload Page
- Drag & drop interface
- Email notification option
- File validation

### Job Details
- Real-time status updates
- Progress indicators
- Download button when complete

### Dashboard
- All jobs overview
- Status badges
- Quick navigation

## 🚀 Deployment

### Backend (Render)
```bash
# Deploy to Render
# Set environment variables in Render dashboard
```

### Frontend (Vercel/Netlify)
```bash
# Build for production
npm run build

# Deploy dist folder
```

## 📝 Environment Variables

**Backend (.env)**
```
DATABASE_URL=mysql+pymysql://user:pass@host/db
REDIS_URL=redis://host:6379/0
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=email@gmail.com
SMTP_PASSWORD=app-password
SMTP_FROM=email@gmail.com
BASE_URL=https://your-api.com
```

**Frontend (.env)**
```
VITE_API_URL=http://localhost:8000
```

## 🔧 Development

**Backend:**
```bash
# Run tests
pytest

# Format code
black app/

# Lint
flake8 app/
```

**Frontend:**
```bash
# Run dev server
npm run dev

# Build
npm run build

# Preview build
npm run preview
```

## 📄 License

MIT License

## 🤝 Contributing

Contributions welcome! Please open an issue or PR.

## 📧 Support

For issues or questions, please open a GitHub issue.

---

Built with ❤️ using FastAPI + React
