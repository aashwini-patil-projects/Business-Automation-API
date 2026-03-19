# 🚀 Quick Start Guide

**Get up and running in 10 minutes!**

This guide is for absolute beginners. Follow these steps exactly.

---

## ✅ Step 1: Install Prerequisites (One-time setup)

### 1.1 Install Python
1. Go to https://www.python.org/downloads/
2. Download Python 3.8 or higher
3. **IMPORTANT:** Check "Add Python to PATH" during installation
4. Verify: Open terminal and type `python --version`

### 1.2 Install MySQL
1. Go to https://dev.mysql.com/downloads/installer/
2. Download MySQL Installer
3. Install with default settings
4. Remember your root password!
5. Verify: Open terminal and type `mysql --version`

### 1.3 Install Node.js (for frontend)
1. Go to https://nodejs.org/
2. Download LTS version
3. Install with default settings
4. Verify: Open terminal and type `node --version`

### 1.4 Install Docker (for Redis)
1. Go to https://www.docker.com/products/docker-desktop
2. Download Docker Desktop
3. Install and start Docker Desktop
4. Verify: Open terminal and type `docker --version`

---

## 📥 Step 2: Download the Project

```bash
# Clone the repository
git clone https://github.com/yourusername/business-automation-api.git

# Go into the project folder
cd business-automation-api
```

---

## ⚙️ Step 3: Setup Backend

### 3.1 Install Python Packages

```bash
pip install -r requirements.txt
```

Wait for all packages to install (may take 2-3 minutes).

### 3.2 Setup MySQL Database

Open MySQL command line:

```bash
mysql -u root -p
```

Enter your MySQL password, then run:

```sql
CREATE DATABASE business_automation_db;
EXIT;
```

### 3.3 Initialize Database Tables

```bash
python init_db.py
```

You should see: "✅ Database initialized successfully!"

### 3.4 Configure Environment

```bash
# Copy example environment file
copy .env.example .env
```

Open `.env` file in notepad and update:

```env
# Update this line with your MySQL password
DATABASE_URL=mysql+pymysql://root:YOUR_MYSQL_PASSWORD@localhost:3306/business_automation_db

# Keep these as-is for now
REDIS_URL=redis://localhost:6379/0
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587

# Add your Gmail (optional, for email notifications)
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_FROM=your-email@gmail.com

BASE_URL=http://localhost:8001
```

**Save the file!**

---

## 🎨 Step 4: Setup Frontend

```bash
# Go to frontend folder
cd frontend

# Install packages
npm install

# Go back to main folder
cd ..
```

Create `frontend/.env` file:

```env
VITE_API_URL=http://localhost:8001
```

---

## 🏃 Step 5: Start Everything

You need **3 terminals** open. Follow exactly:

### Terminal 1: Start Redis

```bash
docker run -d -p 6379:6379 redis:alpine
```

You should see a long ID. That's good!

### Terminal 2: Start Celery Worker

```bash
run_celery.bat
```

Wait until you see:
```
celery@YOUR-PC ready.
```

**Keep this terminal open!**

### Terminal 3: Start API Server

```bash
run_api.bat
```

Wait until you see:
```
Uvicorn running on http://127.0.0.1:8001
```

**Keep this terminal open!**

### Terminal 4: Start Frontend (Optional)

```bash
cd frontend
npm run dev
```

You should see:
```
Local: http://localhost:5173
```

---

## 🎉 Step 6: Test It!

### Option A: Use Frontend (Easy)

1. Open browser: http://localhost:5173
2. Drag and drop a CSV file
3. Enter your email (optional)
4. Click "Process CSV"
5. Wait for completion
6. Download report!

### Option B: Use API Docs (Advanced)

1. Open browser: http://localhost:8001/docs
2. Click on "POST /jobs/upload"
3. Click "Try it out"
4. Upload a CSV file
5. Click "Execute"
6. Copy the job ID from response
7. Use "GET /jobs/{job_id}" to check status

---

## 🧪 Test Email (Optional)

If you want email notifications:

### 1. Setup Gmail App Password

1. Go to https://myaccount.google.com/security
2. Enable "2-Step Verification"
3. Go to https://myaccount.google.com/apppasswords
4. Create app password for "Mail"
5. Copy the 16-character password
6. Paste in `.env` file as `SMTP_PASSWORD`

### 2. Test Email

```bash
python test_email.py
```

Enter your email when asked. Check your inbox!

---

## ❓ Troubleshooting

### "Command not found" errors

**Problem:** Python/pip/node not found

**Solution:** 
- Restart your terminal
- Make sure you checked "Add to PATH" during installation
- Reinstall with "Add to PATH" option

### "Can't connect to MySQL"

**Problem:** MySQL not running or wrong password

**Solution:**
- Start MySQL service
- Check password in `.env` file
- Make sure database exists: `CREATE DATABASE business_automation_db;`

### "Redis connection refused"

**Problem:** Redis not running

**Solution:**
```bash
docker run -d -p 6379:6379 redis:alpine
```

### "No email received"

**Problem:** Celery worker not running or wrong email config

**Solution:**
- Make sure Terminal 2 (Celery) is running
- Check Gmail app password in `.env`
- Run diagnostic: `python diagnose_email.py`

### "Port already in use"

**Problem:** Another app using the port

**Solution:**
- Close other apps using port 8001
- Or change port in `run_api.bat`: `--port 8002`

---

## 🎯 Quick Commands Reference

```bash
# Start Redis
docker run -d -p 6379:6379 redis:alpine

# Start Celery (keep terminal open)
run_celery.bat

# Start API (keep terminal open)
run_api.bat

# Start Frontend (keep terminal open)
cd frontend && npm run dev

# Test email
python test_email.py

# Check system status
python diagnose_email.py

# Reset database
python reset_db.py
```

---

## 📚 Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check [API Documentation](http://localhost:8001/docs) for all endpoints
- See [EMAIL_TROUBLESHOOTING.md](EMAIL_TROUBLESHOOTING.md) for email issues
- Join discussions on GitHub

---

## 🆘 Still Need Help?

1. Run diagnostic: `python diagnose_email.py`
2. Check all 3 terminals are running
3. Read error messages carefully
4. Search existing GitHub issues
5. Create new issue with error details

---

## ✅ Success Checklist

- [ ] Python installed and in PATH
- [ ] MySQL installed and running
- [ ] Node.js installed
- [ ] Docker installed and running
- [ ] Project downloaded
- [ ] Python packages installed
- [ ] Database created and initialized
- [ ] `.env` file configured
- [ ] Frontend packages installed
- [ ] Redis running (Terminal 1)
- [ ] Celery running (Terminal 2)
- [ ] API running (Terminal 3)
- [ ] Can access http://localhost:8001/docs
- [ ] Can upload CSV and get report

---

**Congratulations! You're all set! 🎉**

Now upload a CSV file and watch the magic happen!
