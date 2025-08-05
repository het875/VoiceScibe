#!/usr/bin/env python3
"""
Setup script for VoiceScribe application
"""

import os
import sys
import subprocess
import platform

def install_package(package):
    """Install a Python package"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        return True
    except subprocess.CalledProcessError:
        return False

def setup_environment():
    """Setup the development environment"""
    print("Setting up VoiceScribe environment...")
    
    # Required packages
    packages = [
        "customtkinter",
        "Pillow",
        "SpeechRecognition",
        "pyaudio",
        "pyttsx3",
        "googletrans==4.0.0rc1",
        "transliterate",
        "indic-transliteration",
        "langdetect",
        "python-docx",
        "fpdf2",
        "reportlab"
    ]
    
    failed_packages = []
    
    for package in packages:
        print(f"Installing {package}...")
        if install_package(package):
            print(f"✓ {package} installed successfully")
        else:
            print(f"✗ Failed to install {package}")
            failed_packages.append(package)
    
    if failed_packages:
        print(f"\nFailed to install: {', '.join(failed_packages)}")
        print("Please install them manually:")
        for pkg in failed_packages:
            print(f"  pip install {pkg}")
        return False
    
    print("\n✓ All packages installed successfully!")
    return True

def setup_directories():
    """Create necessary directories"""
    directories = ["data", "exports", "assets"]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✓ Created directory: {directory}")

def check_system_requirements():
    """Check system requirements"""
    print("Checking system requirements...")
    
    # Check Python version
    python_version = sys.version_info
    if python_version < (3, 8):
        print("✗ Python 3.8 or higher is required")
        return False
    else:
        print(f"✓ Python {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    # Check platform
    system = platform.system()
    print(f"✓ Platform: {system}")
    
    # Check for microphone (optional)
    try:
        import pyaudio
        p = pyaudio.PyAudio()
        if p.get_device_count() > 0:
            print("✓ Audio devices detected")
        else:
            print("⚠ No audio devices detected - voice features may not work")
        p.terminate()
    except:
        print("⚠ Could not check audio devices")
    
    return True

def create_desktop_shortcut():
    """Create desktop shortcut (Windows only)"""
    if platform.system() != "Windows":
        return
    
    try:
        import winshell
        from win32com.client import Dispatch
        
        desktop = winshell.desktop()
        path = os.path.join(desktop, "VoiceScribe.lnk")
        target = os.path.join(os.getcwd(), "main.py")
        wDir = os.getcwd()
        icon = target
        
        shell = Dispatch('WScript.Shell')
        shortcut = shell.CreateShortCut(path)
        shortcut.Targetpath = sys.executable
        shortcut.Arguments = f'"{target}"'
        shortcut.WorkingDirectory = wDir
        shortcut.IconLocation = icon
        shortcut.save()
        
        print("✓ Desktop shortcut created")
    except ImportError:
        print("⚠ Could not create desktop shortcut (winshell not available)")
    except Exception as e:
        print(f"⚠ Could not create desktop shortcut: {e}")

def main():
    """Main setup function"""
    print("VoiceScribe Setup")
    print("=" * 50)
    
    # Check system requirements
    if not check_system_requirements():
        print("System requirements not met. Exiting...")
        sys.exit(1)
    
    print("\n" + "=" * 50)
    
    # Setup directories
    print("Creating directories...")
    setup_directories()
    
    print("\n" + "=" * 50)
    
    # Install packages
    if not setup_environment():
        print("Package installation failed. Please install manually.")
        sys.exit(1)
    
    print("\n" + "=" * 50)
    
    # Create shortcut
    create_desktop_shortcut()
    
    print("\n" + "=" * 50)
    print("Setup completed successfully!")
    print("\nTo run VoiceScribe:")
    print("  python main.py")
    print("\nOr use the desktop shortcut (if created)")

if __name__ == "__main__":
    main()
