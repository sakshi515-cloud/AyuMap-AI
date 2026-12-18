@echo off
title AYUSH EMR - NAMASTE and ICD-11 TM2 Mapping
cd /d "%~dp0"
echo ==============================================================
echo Starting AYUSH EMR Doctor Workspace...
echo URL: http://127.0.0.1:5000
echo ==============================================================
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" run.py
) else (
    python run.py
)
pause
