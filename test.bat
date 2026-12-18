@echo off
title NAMASTE and ICD-11 TM2 System Verification
set "PATH=C:\ProgramData\anaconda3;C:\ProgramData\anaconda3\Scripts;C:\ProgramData\anaconda3\Library\bin;%PATH%"
cd /d "%~dp0"
echo ==============================================================
echo Running 10-Point Verification Test Suite...
echo ==============================================================
if exist "C:\ProgramData\anaconda3\python.exe" (
    "C:\ProgramData\anaconda3\python.exe" test_system.py
) else (
    python test_system.py
)
pause
