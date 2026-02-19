#!/usr/bin/env python3
"""
Build script to create a standalone desktop application
Uses PyInstaller to package the YouTube Downloader
"""

import subprocess
import shutil
import os
from pathlib import Path

def build_executable():
    """Build the desktop application executable"""
    
    print("=" * 60)
    print("YouTube Downloader - Desktop App Builder")
    print("=" * 60)
    
    # Clean previous builds
    print("\n🧹 Cleaning previous builds...")
    for folder in ["build", "dist", "__pycache__"]:
        if Path(folder).exists():
            shutil.rmtree(folder)
            print(f"   ✓ Removed {folder}/")
    
    # Remove old spec files
    for spec_file in Path(".").glob("*.spec"):
        spec_file.unlink()
        print(f"   ✓ Removed {spec_file.name}")
    
    # Build executable
    print("\n🔨 Building executable...")
    cmd = [
        "pyinstaller",
        "--name=YouTube Downloader",
        "--onefile",
        "--windowed",
        "--icon=NONE",
        "--hidden-import=customtkinter",
        "--hidden-import=yt_dlp",
        "Downloadyt.py"
    ]
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("   ✓ Build successful!")
        
    except subprocess.CalledProcessError as e:
        print(f"   ✗ Build failed: {e}")
        print(f"   Error: {e.stderr}")
        return False
    
    # Display result
    exe_path = Path("dist") / "YouTube Downloader.exe"
    if exe_path.exists():
        print(f"\n✅ Desktop application created successfully!")
        print(f"   Location: {exe_path.absolute()}")
        print(f"   Size: {exe_path.stat().st_size / (1024*1024):.1f} MB")
    else:
        print("\n❌ Executable not found")
        return False
    
    # Cleanup
    print("\n🧹 Cleaning build files...")
    shutil.rmtree("build")
    if Path("__pycache__").exists():
        shutil.rmtree("__pycache__")
    
    for spec_file in Path(".").glob("*.spec"):
        spec_file.unlink()
    
    print("\n" + "=" * 60)
    print("✅ Ready to use! Double-click 'YouTube Downloader.exe'")
    print("=" * 60)
    
    return True


if __name__ == "__main__":
    build_executable()
