@echo off
REM Auto-run FFmpeg installer
cd /d "%~dp0"
echo Installing FFmpeg...
echo.
python install_ffmpeg.py
pause
