@echo off
REM Build Desktop Application using PyInstaller
echo Building YouTube Downloader Desktop Application...
echo.

REM Clean previous builds
if exist "build" rmdir /s /q build
if exist "dist" rmdir /s /q dist
if exist "*.spec" del *.spec

REM Create executable with better settings
pyinstaller --name="YouTube Downloader" ^
    --onefile ^
    --windowed ^
    --icon=NONE ^
    --add-data="C:\Users\HP\AppData\Local\Programs\Python\Python315\Lib\site-packages\customtkinter:customtkinter" ^
    Downloadyt.py

echo.
echo ============================================
echo Build Complete!
echo The executable is in the 'dist' folder
echo ============================================
pause
