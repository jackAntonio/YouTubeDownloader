#!/usr/bin/env python3
"""
Package YouTube Downloader as a portable application
Creates a distributable folder that can be run on any PC with Python
"""

import shutil
import os
from pathlib import Path
import json
from datetime import datetime


def create_portable_package():
    """Create a portable, standalone package"""
    
    print("=" * 80)
    print("YouTube Downloader - Portable Package Creator")
    print("=" * 80)
    print()
    
    # Define package structure
    package_name = "YouTubeDownloader_v1.0"
    package_dir = Path(package_name)
    
    # Clean old package if exists
    if package_dir.exists():
        print(f"🧹 Removing old package: {package_dir}/")
        shutil.rmtree(package_dir)
    
    # Create package directory
    print(f"📁 Creating package: {package_dir}/")
    package_dir.mkdir(parents=True, exist_ok=True)
    
    # Files to include
    files_to_copy = [
        ('Downloadyt.py', 'app/Downloadyt.py'),
        ('YouTube Downloader.vbs', 'YouTube Downloader.vbs'),
        ('YouTube Downloader.bat', 'YouTube Downloader.bat'),
        ('install_ffmpeg.py', 'install_ffmpeg.py'),
        ('create_icon.py', 'create_icon.py'),
        ('README.md', 'README.md'),
    ]
    
    print("\n📋 Copying application files...")
    
    for src, dst in files_to_copy:
        src_path = Path(src)
        dst_path = package_dir / dst
        
        if src_path.exists():
            dst_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_path, dst_path)
            print(f"   ✓ {src} → {dst}")
        else:
            print(f"   ⚠ Skipped (not found): {src}")
    
    # Create INSTALL.txt
    install_instructions = """╔═══════════════════════════════════════════════════════════════╗
║         YouTube Downloader - Installation Instructions      ║
╚═══════════════════════════════════════════════════════════════╝

🚀 QUICK START:

1. Double-click:  "YouTube Downloader.vbs"
   (Application launches without console window)

OR

2. Double-click:  "YouTube Downloader.bat"
   (Application with visible console for debugging)


📋 REQUIREMENTS:

✓ Python 3.7+ (download from python.org if needed)
✓ Internet connection


🔧 FIRST TIME SETUP:

1. Install FFmpeg (required for MP3 conversion):
   - Double-click:  "INSTALL_FFMPEG.bat"
   
   OR
   
   - Open Command Prompt in this folder
   - Run: python install_ffmpeg.py

2. Then launch the app as described above


📂 FOLDER CONTENTS:

├── Downloadyt.py                 Main application
├── YouTube Downloader.vbs        Launcher (no console)
├── YouTube Downloader.bat        Launcher (with console)
├── INSTALL_FFMPEG.bat            FFmpeg installer
├── install_ffmpeg.py             FFmpeg Python installer
├── create_icon.py                Icon creator
├── README.md                      Full documentation
└── INSTALL.txt                   This file


⚠️ TROUBLESHOOTING:

❌ "Python not found"
   → Install Python from python.org
   → Make sure to check "Add Python to PATH"

❌ "FFmpeg not found" (when converting to MP3)
   → Run: python install_ffmpeg.py

❌ "Module not found"
   → Open Command Prompt in this folder
   → Run: pip install customtkinter yt-dlp

✅ For more help, see README.md


🌐 WEB RESOURCES:

Python:        https://python.org
CustomTkinter: https://github.com/TomSchimansky/CustomTkinter
yt-dlp:        https://github.com/yt-dlp/yt-dlp
FFmpeg:        https://ffmpeg.org


📝 VERSION INFO:

App:      YouTube Downloader v1.0
Created:  {date}
License:  Free to use and distribute


═══════════════════════════════════════════════════════════════

Need help? Check README.md or visit the project repository.

═══════════════════════════════════════════════════════════════
""".format(date=datetime.now().strftime("%Y-%m-%d"))
    
    install_path = package_dir / 'INSTALL.txt'
    with open(install_path, 'w', encoding='utf-8') as f:
        f.write(install_instructions)
    print(f"   ✓ Created: INSTALL.txt")
    
    # Create batch file for FFmpeg installation
    ffmpeg_batch = """@echo off
REM Auto-run FFmpeg installer
cd /d "%~dp0"
echo Installing FFmpeg...
echo.
python install_ffmpeg.py
pause
"""
    
    ffmpeg_bat_path = package_dir / 'INSTALL_FFMPEG.bat'
    with open(ffmpeg_bat_path, 'w') as f:
        f.write(ffmpeg_batch)
    print(f"   ✓ Created: INSTALL_FFMPEG.bat")
    
    # Create requirements.txt
    requirements = """# YouTube Downloader Dependencies
customtkinter>=5.0.0
yt-dlp>=2024.0.0
Pillow>=10.0.0  # Optional: for icon creation
"""
    
    requirements_path = package_dir / 'requirements.txt'
    with open(requirements_path, 'w') as f:
        f.write(requirements)
    print(f"   ✓ Created: requirements.txt")
    
    # Create PACKAGE_INFO.json
    package_info = {
        "name": "YouTube Downloader",
        "version": "1.0.0",
        "description": "Download YouTube videos as MP3, MP4, or best quality",
        "author": "GitHub Copilot",
        "created": datetime.now().isoformat(),
        "requirements": ["Python 3.7+", "customtkinter", "yt-dlp", "FFmpeg (optional)"],
        "features": [
            "Download as MP3 (audio only)",
            "Download as MP4 (video)",
            "Download best quality (video+audio merged)",
            "Progress bar",
            "Video title preview",
            "Custom output folder"
        ]
    }
    
    info_path = package_dir / 'PACKAGE_INFO.json'
    with open(info_path, 'w', encoding='utf-8') as f:
        json.dump(package_info, f, indent=2, ensure_ascii=False)
    print(f"   ✓ Created: PACKAGE_INFO.json")
    
    # Create app subdirectory with organized structure
    app_dir = package_dir / 'app'
    app_dir.mkdir(parents=True, exist_ok=True)
    
    print("\n" + "=" * 80)
    print(f"✅ Portable package created successfully!")
    print("=" * 80)
    print()
    print(f"📦 Package location: {package_dir.absolute()}")
    print(f"📊 Size: {get_directory_size(package_dir)}")
    print()
    print("🚀 Next steps:")
    print(f"   1. Open the '{package_name}' folder")
    print(f"   2. Read 'INSTALL.txt' for setup instructions")
    print(f"   3. (Optional) Run 'INSTALL_FFMPEG.bat' for MP3 support")
    print(f"   4. Double-click 'YouTube Downloader.vbs' to launch")
    print()
    print("📤 To distribute:")
    print(f"   - ZIP the entire '{package_name}' folder")
    print(f"   - Share with others - they just need Python installed!")
    print()
    
    return package_dir


def get_directory_size(path):
    """Calculate directory size in MB"""
    total = 0
    try:
        for dirpath, dirnames, filenames in os.walk(path):
            for f in filenames:
                fp = os.path.join(dirpath, f)
                if os.path.exists(fp):
                    total += os.path.getsize(fp)
    except:
        pass
    
    mb = total / (1024 * 1024)
    return f"{mb:.2f} MB"


def create_distribution_zip():
    """Create a ZIP file for easy distribution"""
    
    package_dir = Path("YouTubeDownloader_v1.0")
    
    if not package_dir.exists():
        print("⚠️ Package not found. Create it first.")
        return None
    
    print("\n📦 Creating distribution ZIP...")
    
    zip_name = "YouTubeDownloader_v1.0"
    zip_path = f"../{zip_name}"
    
    try:
        shutil.make_archive(zip_path, 'zip', '.', 'YouTubeDownloader_v1.0')
        zip_file = Path(f"{zip_path}.zip")
        
        if zip_file.exists():
            size = zip_file.stat().st_size / (1024 * 1024)
            print(f"✅ ZIP created: {zip_file.absolute()}")
            print(f"   Size: {size:.2f} MB")
            return zip_file
        else:
            print("⚠️ ZIP creation failed")
            return None
            
    except Exception as e:
        print(f"⚠️ Error creating ZIP: {e}")
        return None


if __name__ == "__main__":
    package_path = create_portable_package()
    
    if package_path and package_path.exists():
        print("\n💾 Would you like to create a distribution ZIP?")
        print("   This will make it easier to share with others.")
        create_distribution_zip()
    
    print("\n" + "=" * 80)
    print("✅ All done! Your application is ready to distribute.")
    print("=" * 80)
