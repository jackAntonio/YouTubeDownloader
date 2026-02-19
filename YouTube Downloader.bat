@echo off
REM YouTube Downloader - Desktop Application Launcher
REM This launcher runs the Python GUI application

setlocal enabledelayedexpansion

REM Get the directory of this batch file
cd /d "%~dp0"

REM Set window title
title YouTube Downloader

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo ERROR: Python not found in system PATH
    echo.
    echo Please ensure Python is properly installed and added to PATH
    echo Or use the YouTube Downloader.vbs launcher instead
    echo.
    pause
    exit /b 1
)

REM Run the application
python Downloadyt.py

REM This batch file will close automatically when the app closes

