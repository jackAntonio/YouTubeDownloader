#!/usr/bin/env python3
"""
Build script using Nuitka to create a standalone desktop application
Nuitka is more compatible with recent Python versions
"""

import subprocess
import shutil
import os
from pathlib import Path

def build_executable():
    """Build the desktop application executable using Nuitka"""
    
    print("=" * 70)
    print("YouTube Downloader - Desktop App Builder (Nuitka)")
    print("=" * 70)
    
    # Clean previous builds
    print("\n🧹 Cleaning previous builds...")
    for folder in ["build", "__pycache__", "Downloadyt.dist", "Downloadyt.build"]:
        if Path(folder).exists():
            shutil.rmtree(folder)
            print(f"   ✓ Removed {folder}/")
    
    # Build executable with Nuitka
    print("\n🔨 Compiling with Nuitka (this may take a few minutes)...\n")
    
    cmd = [
        "python",
        "-m",
        "nuitka",
        "--onefile",
        "--windows-console-mode=hide",
        "--output-dir=build",
        "--follow-imports",
        "--include-package=yt_dlp",
        "--include-package=customtkinter",
        "Downloadyt.py"
    ]
    
    try:
        result = subprocess.run(cmd, check=True)
        print("\n   ✓ Compilation successful!")
        
    except subprocess.CalledProcessError as e:
        print(f"\n   ✗ Build failed: {e}")
        return False
    
    # Find and display the executable
    exe_files = list(Path("build").glob("Downloadyt*.exe"))
    
    if exe_files:
        exe_path = exe_files[0]
        print(f"\n✅ Desktop application created successfully!")
        print(f"   Location: {exe_path.absolute()}")
        print(f"   Size: {exe_path.stat().st_size / (1024*1024):.1f} MB")
        
        # Rename to a nicer name
        new_name = Path("build") / "YouTube Downloader.exe"
        exe_path.rename(new_name)
        print(f"   Renamed to: {new_name.absolute()}")
    else:
        print("\n❌ Executable not found")
        print("   Check the build folder for compilation artifacts")
        return False
    
    # Cleanup
    print("\n🧹 Cleaning temporary files...")
    cleanup_dirs = [
        Path("Downloadyt.build"),
        Path("build/Downloadyt.build"),
        Path("build/Downloadyt.dist"),
        Path("__pycache__")
    ]
    
    for folder in cleanup_dirs:
        if folder.exists():
            try:
                shutil.rmtree(folder)
            except:
                pass
    
    print("\n" + "=" * 70)
    print("✅ Ready to use! Double-click 'YouTube Downloader.exe' in the build folder")
    print("=" * 70)
    return True


if __name__ == "__main__":
    build_executable()
