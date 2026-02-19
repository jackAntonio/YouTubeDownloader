#!/usr/bin/env python3
"""
Setup Desktop Application - Creates desktop shortcut and Start Menu entry
for the YouTube Downloader application
"""

import os
import sys
from pathlib import Path
import winreg

def create_desktop_shortcut():
    """Create a shortcut on the desktop"""
    try:
        from win32com.client import Dispatch
        
        desktop = Path.home() / "Desktop"
        shortcut_path = desktop / "YouTube Downloader.lnk"
        
        shell = Dispatch("WScript.Shell")
        shortcut = shell.CreateShortCut(str(shortcut_path))
        
        script_dir = Path(__file__).parent.absolute()
        shortcut.TargetPath = str(script_dir / "YouTube Downloader.vbs")
        shortcut.WorkingDirectory = str(script_dir)
        shortcut.Description = "Download videos from YouTube easily"
        shortcut.IconLocation = ""
        
        shortcut.save()
        
        print(f"✓ Desktop shortcut created: {shortcut_path}")
        return True
        
    except ImportError:
        print("⚠ pywin32 not installed, using alternative method...")
        return False
    except Exception as e:
        print(f"✗ Error creating shortcut: {e}")
        return False


def create_start_menu_entry():
    """Create Start Menu entry"""
    try:
        from win32com.client import Dispatch
        
        start_menu = Path.home() / "AppData" / "Roaming" / "Microsoft" / "Windows" / "Start Menu" / "Programs"
        shortcut_path = start_menu / "YouTube Downloader.lnk"
        
        if not start_menu.exists():
            return False
        
        shell = Dispatch("WScript.Shell")
        shortcut = shell.CreateShortCut(str(shortcut_path))
        
        script_dir = Path(__file__).parent.absolute()
        shortcut.TargetPath = str(script_dir / "YouTube Downloader.vbs")
        shortcut.WorkingDirectory = str(script_dir)
        shortcut.Description = "YouTube Video Downloader"
        
        shortcut.save()
        
        print(f"✓ Start Menu entry created")
        return True
        
    except Exception as e:
        print(f"⚠ Could not create Start Menu entry: {e}")
        return False


def main():
    """Main setup function"""
    print("=" * 60)
    print("YouTube Downloader - Desktop Setup")
    print("=" * 60)
    print()
    
    # Check if running from correct directory
    if not Path("Downloadyt.py").exists():
        print("✗ Error: Downloadyt.py not found in current directory")
        print("  Please run this script from the application directory")
        sys.exit(1)
    
    print("Setting up YouTube Downloader as a desktop application...\n")
    
    # Try to install pywin32 for better shortcut support
    try:
        import win32com.client
    except ImportError:
        print("Installing pywin32 for better desktop integration...")
        try:
            import subprocess
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pywin32", "-q"])
            print("✓ pywin32 installed\n")
        except:
            print("⚠ Could not install pywin32 - shortcuts may not work optimally\n")
    
    # Create shortcuts
    desktop_ok = create_desktop_shortcut()
    menu_ok = create_start_menu_entry()
    
    print()
    print("=" * 60)
    
    if desktop_ok or menu_ok:
        print("✅ Setup completed successfully!")
        print()
        print("You can now:")
        print("  • Double-click the desktop shortcut to launch the app")
        print("  • Search for 'YouTube Downloader' in the Start Menu")
        print("  • Or run: YouTube Downloader.vbs")
    else:
        print("⚠ Setup completed with limitations")
        print()
        print("To launch the application:")
        print("  • Double-click 'YouTube Downloader.vbs'")
        print("  • Or double-click 'YouTube Downloader.bat'")
    
    print()
    print("Installation files:")
    print("  • Downloadyt.py - Main application")
    print("  • YouTube Downloader.vbs - Desktop launcher (no console)")
    print("  • YouTube Downloader.bat - Console launcher")
    print("=" * 60)


if __name__ == "__main__":
    main()
