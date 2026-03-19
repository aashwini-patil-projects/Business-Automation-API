# 🐳 Docker Deployment Guide

Deploy the entire application with Docker Compose in minutes!

---

## 📋 Prerequisites

- Docker Desktop installed
- Docker Compose installed (included with Docker Desktop)

---

## 🚀 Quick Start with Docker

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/business-automation-api.git
cd business-automation-api
```

### 2. Create Environment File

```bash
cp .env.example .env
```

Edit `.env` file:

```env
# MySQL Configuration
MYSQL_ROOT_PASSWORD=your_secure_root_password
MYSQL_PASSWORD=your_secure_password

# SMTP Configuration (for email notifications)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_FROM=your-email@gmail.com

# Application URL
BASE_URL=http://localhost:8001
```

### 3. Start All Services

```bash
docker-compose up -d
```

This will start:
- ✅ MySQL database
- ✅ Redis server
- ✅ FastAPI backend
- ✅ Celery worker

### 4. Initialize Database

```bash
docker-compose exec api python init_db.py
```

### 5. Access the Application

- **API:** http://localhost:8001
- **API Docs:** http://localhost:8001/docs
- **Health Check:** http://localhost:8001/health

---

## 📊 Check Status

### View Running Containers

```bash
docker-compose ps
```

You should see:
```
NAME                          STATUS
business_automation_api       Up
business_automation_celery    Up
business_automation_mysql     Up (healthy)
business_automation_redis     Up (healthy)
```

### View Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f api
docker-compose logs -f celery
docker-compose logs -f mysql
docker-compose logs -f redis
```

---

## 🛠 Common Commands

### Start Services

```bash
docker-compose up -d
```

### Stop Services

```bash
docker-compose down
```

### Restart Services

```bash
docker-compose restart
```

### Rebuild After Code Changes

```bash
docker-compose up -d --build
```

### Stop and Remove Everything (including volumes)

```bash
docker-compose down -v
```

---

## 📁 Data Persistence

Data is persisted in Docker volumes:

- **MySQL data:** `mysql_data` volume
- **Uploads:** `./uploads` directory (mounted)
- **Reports:** `./reports` directory (mounted)

---

## 🔧 Troubleshooting

### Check Container Health

```bash
docker-compose ps
```

### View Container Logs

```bash
docker-compose logs -f api
```

### Access Container Shell

```bash
# API container
docker-compose exec api bash

# MySQL container
docker-compose exec mysql bash
```

### Test MySQL Connection

```bash
docker-compose exec mysql mysql -u automation_user -p business_automation_db
```

### Test Redis Connection

```bash
docker-compose exec redis redis-cli ping
```

### Restart Specific Service

```bash
docker-compose restart api
docker-compose restart celery
```

---

## 🌐 Production Deployment

### 1. Update Environment Variables

```env
BASE_URL=https://your-domain.com
MYSQL_ROOT_PASSWORD=very_secure_password
MYSQL_PASSWORD=very_secure_password
```

### 2. Use Production Settings

Create `docker-compose.prod.yml`:

```yaml
version: '3.8'

services:
  api:
    command: gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8001
    environment:
      - ENVIRONMENT=production
```

### 3. Deploy

```bash
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
```

### 4. Setup Nginx Reverse Proxy

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

---

## 📊 Monitoring

### Check Resource Usage

```bash
docker stats
```

### Check Disk Usage

```bash
docker system df
```

### Clean Up Unused Resources

```bash
docker system prune -a
```

---

## 🔄 Updates and Maintenance

### Update Application

```bash
# Pull latest code
git pull

# Rebuild and restart
docker-compose up -d --build
```

### Backup Database

```bash
docker-compose exec mysql mysqldump -u root -p business_automation_db > backup.sql
```

### Restore Database

```bash
docker-compose exec -T mysql mysql -u root -p business_automation_db < backup.sql
```

---

## 🆘 Common Issues

### Port Already in Use

**Error:** `Bind for 0.0.0.0:8001 failed: port is already allocated`

**Solution:**
```bash
# Change port in docker-compose.yml
ports:
  - "8002:8001"  # Use 8002 instead
```

### MySQL Connection Failed

**Error:** `Can't connect to MySQL server`

**Solution:**
```bash
# Wait for MySQL to be ready
docker-compose logs mysql

# Check health status
docker-compose ps
```

### Celery Worker Not Processing

**Error:** Jobs stuck in "pending" status

**Solution:**
```bash
# Check Celery logs
docker-compose logs celery

# Restart Celery
docker-compose restart celery
```

---

## 📚 Additional Resources

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Main README](README.md)

---

**Happy Deploying! 🚀**
