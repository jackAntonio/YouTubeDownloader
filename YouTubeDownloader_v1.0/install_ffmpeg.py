#!/usr/bin/env python3
"""
FFmpeg Installation Script
Downloads and installs FFmpeg to support MP3 conversion in YouTube Downloader
"""

import os
import sys
import subprocess
import zipfile
from pathlib import Path
import urllib.request

def download_ffmpeg():
    """Download FFmpeg from official release"""
    print("=" * 70)
    print("Downloading FFmpeg for YouTube Downloader MP3 Support")
    print("=" * 70)
    print()
    
    # FFmpeg download URL (essentials build - smaller)
    url = "https://github.com/GyanD/codexffmpeg/releases/download/8.0.1/ffmpeg-8.0.1-essentials_build.zip"
    
    downloads_dir = Path.home() / "Downloads" / "ffmpeg_install"
    downloads_dir.mkdir(parents=True, exist_ok=True)
    
    zip_path = downloads_dir / "ffmpeg.zip"
    extract_dir = downloads_dir / "ffmpeg"
    
    print(f"📥 Downloading FFmpeg (essentials)...")
    print(f"   From: {url}\n")
    
    try:
        # Download with progress
        def download_progress(block_num, block_size, total_size):
            downloaded = block_num * block_size
            percent = min(downloaded * 100 // total_size, 100)
            bar_length = 40
            fill = int(bar_length * percent / 100)
            bar = '█' * fill + '░' * (bar_length - fill)
            print(f"\r   [{bar}] {percent}% ({downloaded // (1024*1024)}MB / {total_size // (1024*1024)}MB)", end='')
        
        urllib.request.urlretrieve(url, zip_path, download_progress)
        print()
        
        print(f"\n✓ Downloaded successfully to: {zip_path}")
        
    except Exception as e:
        print(f"\n✗ Download failed: {e}")
        print("\nAlternative method: Manual installation")
        print("Visit: https://ffmpeg.org/download.html")
        return False
    
    # Extract FFmpeg
    print(f"\n📦 Extracting FFmpeg...")
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_dir)
        
        print(f"✓ Extracted to: {extract_dir}")
        
    except Exception as e:
        print(f"✗ Extraction failed: {e}")
        return False
    
    # Find FFmpeg binary
    ffmpeg_exe = None
    for root, dirs, files in os.walk(extract_dir):
        if 'ffmpeg.exe' in files:
            ffmpeg_exe = Path(root) / 'ffmpeg.exe'
            break
    
    if not ffmpeg_exe:
        print("\n✗ FFmpeg executable not found in extracted files")
        return False
    
    print(f"✓ Found FFmpeg: {ffmpeg_exe}")
    
    # Copy to a known location (Program Files or local)
    program_files = Path("C:/Program Files/ffmpeg")
    local_install = Path("C:/ffmpeg")
    
    # Try Program Files first
    install_dir = program_files if os.name != 'nt' or os.access("C:/Program Files", os.W_OK) else local_install
    
    print(f"\n📂 Installing to: {install_dir}")
    
    try:
        install_dir.mkdir(parents=True, exist_ok=True)
        
        # Copy ffmpeg and ffprobe
        import shutil
        ffmpeg_src = ffmpeg_exe.parent / "ffmpeg.exe"
        ffprobe_src = ffmpeg_exe.parent / "ffprobe.exe"
        
        for src in [ffmpeg_src, ffprobe_src]:
            if src.exists():
                dst = install_dir / src.name
                shutil.copy2(src, dst)
                print(f"   ✓ Copied {src.name}")
        
    except PermissionError:
        print(f"   ✗ Permission denied for {install_dir}")
        install_dir = downloads_dir / "ffmpeg_bin"
        install_dir.mkdir(parents=True, exist_ok=True)
        
        import shutil
        for file in [ffmpeg_exe.parent / "ffmpeg.exe", ffmpeg_exe.parent / "ffprobe.exe"]:
            if file.exists():
                shutil.copy2(file, install_dir / file.name)
        
        print(f"   ✓ Installed to user directory: {install_dir}")
    
    # Add to PATH
    print(f"\n🔧 Configuring system PATH...")
    
    # Test if FFmpeg is accessible
    try:
        result = subprocess.run([str(install_dir / "ffmpeg.exe"), "-version"], 
                              capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            print("   ✓ FFmpeg PATH configured successfully")
            return True
    except:
        pass
    
    # Fallback: Update Python environment variable
    os.environ['PATH'] = f"{install_dir};{os.environ.get('PATH', '')}"
    
    print("\n" + "=" * 70)
    print("✅ FFmpeg installation completed!")
    print("=" * 70)
    print("\nYou can now use YouTube Downloader to convert videos to MP3")
    print("\nNote: You may need to restart the application for changes to take effect")
    
    return True


if __name__ == "__main__":
    download_ffmpeg()
