@echo off
call .venv\Scriptsctivate
uvicorn app.main:app --reload --port 3333
