#!/usr/bin/env python3
"""
VoiceScribe - Multilingual Voice-to-Text Book Writing Application

This is the main entry point for the VoiceScribe application.
"""

import sys
import os
import tkinter as tk
from tkinter import messagebox

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def check_dependencies():
    """Check if all required dependencies are installed"""
    missing_deps = []
    
    try:
        import customtkinter
    except ImportError:
        missing_deps.append("customtkinter")
    
    try:
        import speech_recognition
    except ImportError:
        missing_deps.append("SpeechRecognition")
    
    try:
        import pyaudio
    except ImportError:
        missing_deps.append("pyaudio")
    
    try:
        from docx import Document
    except ImportError:
        missing_deps.append("python-docx")
    
    try:
        from fpdf import FPDF
    except ImportError:
        missing_deps.append("fpdf2")
    
    try:
        from reportlab.lib.pagesizes import letter
    except ImportError:
        missing_deps.append("reportlab")
    
    if missing_deps:
        error_msg = f"Missing required dependencies:\n\n"
        error_msg += "\n".join(f"- {dep}" for dep in missing_deps)
        error_msg += "\n\nPlease install them using:\n"
        error_msg += f"pip install {' '.join(missing_deps)}"
        
        # Show error dialog
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Missing Dependencies", error_msg)
        root.destroy()
        return False
    
    return True

def check_microphone():
    """Check if microphone is available"""
    try:
        import speech_recognition as sr
        mic = sr.Microphone()
        with mic as source:
            pass
        return True
    except Exception as e:
        print(f"Warning: Microphone check failed: {e}")
        return False

def main():
    """Main application entry point"""
    print("Starting VoiceScribe...")
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Check microphone (warning only)
    if not check_microphone():
        print("Warning: Microphone may not be available. Voice features may not work.")
    
    try:
        # Import and start the application
        from src.gui.main_window import MainWindow
        
        print("Initializing VoiceScribe...")
        app = MainWindow()
        
        print("VoiceScribe started successfully!")
        print("Ready for voice-to-text book writing...")
        
        # Start the GUI
        app.mainloop()
        
    except ImportError as e:
        error_msg = f"Import error: {e}\n\nPlease ensure all files are properly installed."
        print(error_msg)
        
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Import Error", error_msg)
        root.destroy()
        sys.exit(1)
        
    except Exception as e:
        error_msg = f"An unexpected error occurred: {e}"
        print(error_msg)
        
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Error", error_msg)
        root.destroy()
        sys.exit(1)

if __name__ == "__main__":
    main()
