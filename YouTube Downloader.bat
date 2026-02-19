::[Bat To Exe Converter]
::
::YAwzoRdxOk+EWAjk
::fBw5plQjdCyDJGyX8VAjFDNkcCuMOU+oD6MZ1Mru/e+Gt3EtRu04ao7W17WaKe8dqlX9YZ4i2EZjl944GRldQTakeQE4pm9Gs3bLPsST0w==
::YAwzuBVtJxjWCl3EqQJgSA==
::ZR4luwNxJguZRRnk
::Yhs/ulQjdF+5
::cxAkpRVqdFKZSDk=
::cBs/ulQjdF+5
::ZR41oxFsdFKZSDk=
::eBoioBt6dFKZSDk=
::cRo6pxp7LAbNWATEpCI=
::egkzugNsPRvcWATEpCI=
::dAsiuh18IRvcCxnZtBJQ
::cRYluBh/LU+EWAnk
::YxY4rhs+aU+JeA==
::cxY6rQJ7JhzQF1fEqQJQ
::ZQ05rAF9IBncCkqN+0xwdVs0
::ZQ05rAF9IAHYFVzEqQJQ
::eg0/rx1wNQPfEVWB+kM9LVsJDGQ=
::fBEirQZwNQPfEVWB+kM9LVsJDGQ=
::cRolqwZ3JBvQF1fEqQJQ
::dhA7uBVwLU+EWDk=
::YQ03rBFzNR3SWATElA==
::dhAmsQZ3MwfNWATElA==
::ZQ0/vhVqMQ3MEVWAtB9wSA==
::Zg8zqx1/OA3MEVWAtB9wSA==
::dhA7pRFwIByZRRnk
::Zh4grVQjdCyDJGyX8VAjFDNkcCuMOU+oD6MZ1Mru/e+Gt3EtRu04ao7W17WaKe8dqlX9YZ4i2EZjl944GRldWh28YAM7qGpHpCqAL8L8
::YB416Ek+ZG8=
::
::
::978f952a14a936cc963da21a135fa983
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

