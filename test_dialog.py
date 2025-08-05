#!/usr/bin/env python3
"""
Quick test for the VoiceScribe dialog system
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_dialog():
    """Test the book creation dialog"""
    import customtkinter as ctk
    from src.gui.dialogs import BookDetailsDialog
    
    # Set appearance
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    
    # Create root window
    root = ctk.CTk()
    root.title("Dialog Test")
    root.geometry("400x300")
    root.withdraw()  # Hide main window
    
    def on_book_created(data):
        print("Book creation successful!")
        print(f"Data received: {data}")
        root.quit()
    
    # Create and show dialog
    dialog = BookDetailsDialog(root, "Create New Book", callback=on_book_created)
    
    # Start event loop
    root.mainloop()

if __name__ == "__main__":
    test_dialog()
