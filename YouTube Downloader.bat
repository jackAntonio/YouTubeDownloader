@echo off
REM YouTube Downloader Desktop Application Launcher
REM This batch file runs the application with a hidden console window

setlocal enabledelayedexpansion

REM Get the directory of this batch file
cd /d "%~dp0"

REM Run the Python script
python Downloadyt.py

REM If Python is not in PATH, try the full path
if errorlevel 1 (
    "C:\Users\HP\AppData\Local\Programs\Python\Python315\python.exe" Downloadyt.py
)

REM Keep console open if there's an error
if errorlevel 1 (
    pause
)
