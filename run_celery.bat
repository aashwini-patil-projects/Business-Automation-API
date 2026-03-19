@echo off
celery -A app.celery worker --loglevel=info --pool=solo
