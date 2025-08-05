import customtkinter as ctk
from typing import Callable, Optional
from ..utils.language_config import get_language_list

class BookDetailsDialog(ctk.CTkToplevel):
    """Dialog for creating a new book or editing book details"""
    
    def __init__(self, parent, title="New Book", book_data=None, callback: Callable = None):
        super().__init__(parent)
        self.callback = callback
        self.book_data = book_data or {}
        
        # Configure window
        self.title(title)
        self.geometry("600x750")
        self.resizable(False, False)
        
        # Make modal
        self.transient(parent)
        self.grab_set()
        
        # Center window
        self.center_window()
        
        # Bind Enter key to save action
        self.bind('<Return>', lambda event: self.save_action())
        self.bind('<Escape>', lambda event: self.cancel_action())
        
        # Create form
        self.create_form()
        
        # Load data if editing
        if book_data:
            self.load_data()
        
        # Focus on first field
        self.title_entry.focus()
    
    def center_window(self):
        """Center the window on screen"""
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (600 // 2)
        y = (self.winfo_screenheight() // 2) - (750 // 2)
        self.geometry(f"600x750+{x}+{y}")
    
    def create_form(self):
        """Create the form elements"""
        # Main frame
        main_frame = ctk.CTkFrame(self)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Title
        title_label = ctk.CTkLabel(main_frame, text="Book Details", 
                                  font=ctk.CTkFont(size=24, weight="bold"))
        title_label.pack(pady=(15, 25))
        
        # Instruction text
        instruction_label = ctk.CTkLabel(
            main_frame, 
            text="Fill in the details below to create your book. Fields marked with * are required.",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        instruction_label.pack(pady=(0, 20))
        
        # Book Title
        title_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        title_frame.pack(fill="x", padx=20, pady=(0, 15))
        
        ctk.CTkLabel(title_frame, text="📖 Book Title *", 
                    font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w")
        self.title_entry = ctk.CTkEntry(title_frame, placeholder_text="Enter book title", height=35)
        self.title_entry.pack(fill="x", pady=(5, 0))
        
        # Subtitle
        subtitle_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        subtitle_frame.pack(fill="x", padx=20, pady=(0, 15))
        
        ctk.CTkLabel(subtitle_frame, text="📝 Subtitle", 
                    font=ctk.CTkFont(size=14)).pack(anchor="w")
        self.subtitle_entry = ctk.CTkEntry(subtitle_frame, placeholder_text="Enter subtitle (optional)", height=35)
        self.subtitle_entry.pack(fill="x", pady=(5, 0))
        
        # Author Name
        author_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        author_frame.pack(fill="x", padx=20, pady=(0, 15))
        
        ctk.CTkLabel(author_frame, text="👤 Author Name *", 
                    font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w")
        self.author_entry = ctk.CTkEntry(author_frame, placeholder_text="Enter author name", height=35)
        self.author_entry.pack(fill="x", pady=(5, 0))
        
        # Description
        desc_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        desc_frame.pack(fill="x", padx=20, pady=(0, 20))
        
        ctk.CTkLabel(desc_frame, text="📄 Description", 
                    font=ctk.CTkFont(size=14)).pack(anchor="w")
        self.description_text = ctk.CTkTextbox(desc_frame, height=100)
        self.description_text.pack(fill="x", pady=(5, 0))
        
        # Language selection frame
        lang_main_frame = ctk.CTkFrame(main_frame)
        lang_main_frame.pack(fill="x", padx=20, pady=(10, 20))
        
        lang_title = ctk.CTkLabel(
            lang_main_frame, 
            text="🌍 Language Settings", 
            font=ctk.CTkFont(size=16, weight="bold")
        )
        lang_title.pack(pady=(15, 10))
        
        lang_frame = ctk.CTkFrame(lang_main_frame)
        lang_frame.pack(fill="x", padx=15, pady=(0, 15))
        
        # Input Language
        input_lang_frame = ctk.CTkFrame(lang_frame)
        input_lang_frame.pack(side="left", fill="both", expand=True, padx=(15, 7), pady=15)
        
        ctk.CTkLabel(input_lang_frame, text="🎤 Voice Input Language *", 
                    font=ctk.CTkFont(size=13, weight="bold")).pack(pady=(15, 8))
        
        self.input_language_var = ctk.StringVar(value="English")
        self.input_language_menu = ctk.CTkOptionMenu(
            input_lang_frame,
            values=get_language_list(),
            variable=self.input_language_var,
            height=35,
            font=ctk.CTkFont(size=12)
        )
        self.input_language_menu.pack(fill="x", padx=15, pady=(0, 15))
        
        # Output Language
        output_lang_frame = ctk.CTkFrame(lang_frame)
        output_lang_frame.pack(side="right", fill="both", expand=True, padx=(7, 15), pady=15)
        
        ctk.CTkLabel(output_lang_frame, text="📝 Book Writing Language *", 
                    font=ctk.CTkFont(size=13, weight="bold")).pack(pady=(15, 8))
        
        self.output_language_var = ctk.StringVar(value="English")
        self.output_language_menu = ctk.CTkOptionMenu(
            output_lang_frame,
            values=get_language_list(),
            variable=self.output_language_var,
            height=35,
            font=ctk.CTkFont(size=12)
        )
        self.output_language_menu.pack(fill="x", padx=15, pady=(0, 15))
        
        # Info label
        info_label = ctk.CTkLabel(
            lang_main_frame, 
            text="ℹ️ Note: Voice input will be converted to the selected writing language script\n(This is script conversion, not translation)",
            font=ctk.CTkFont(size=11),
            text_color="gray",
            justify="center"
        )
        info_label.pack(pady=(0, 15))
        
        # Buttons
        button_frame = ctk.CTkFrame(main_frame)
        button_frame.pack(fill="x", padx=20, pady=(20, 25))
        
        # Status label for validation feedback
        self.status_label = ctk.CTkLabel(
            button_frame,
            text="",
            font=ctk.CTkFont(size=12),
            text_color="red"
        )
        self.status_label.pack(pady=(10, 15))
        
        # Button container
        button_container = ctk.CTkFrame(button_frame, fg_color="transparent")
        button_container.pack(fill="x", pady=(0, 15))
        
        # Create Book button (primary action)
        self.save_button = ctk.CTkButton(
            button_container, 
            text="✓ CREATE BOOK" if not self.book_data else "✓ SAVE CHANGES",
            command=self.save_action,
            height=50,
            width=180,
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color="#1f538d",
            hover_color="#14375e",
            corner_radius=8
        )
        self.save_button.pack(side="right", padx=(0, 20))
        
        # Cancel button
        self.cancel_button = ctk.CTkButton(
            button_container, 
            text="✗ Cancel",
            command=self.cancel_action,
            height=50,
            width=120,
            font=ctk.CTkFont(size=14),
            fg_color="#666666",
            hover_color="#555555",
            corner_radius=8
        )
        self.cancel_button.pack(side="right", padx=(0, 15))
        
        # Keyboard shortcuts info
        shortcuts_label = ctk.CTkLabel(
            button_frame,
            text="💡 Tip: Press Enter to create book, Esc to cancel",
            font=ctk.CTkFont(size=10),
            text_color="gray"
        )
        shortcuts_label.pack(pady=(0, 10))
    
    def load_data(self):
        """Load existing book data into form"""
        self.title_entry.insert(0, self.book_data.get('title', ''))
        self.subtitle_entry.insert(0, self.book_data.get('subtitle', ''))
        self.author_entry.insert(0, self.book_data.get('author_name', ''))
        self.description_text.insert("1.0", self.book_data.get('description', ''))
        
        if self.book_data.get('input_language'):
            self.input_language_var.set(self.book_data['input_language'])
        if self.book_data.get('output_language'):
            self.output_language_var.set(self.book_data['output_language'])
    
    def validate_form(self) -> bool:
        """Validate form data"""
        # Clear previous status
        self.status_label.configure(text="")
        
        title = self.title_entry.get().strip()
        author = self.author_entry.get().strip()
        
        if not title:
            self.status_label.configure(text="❌ Please enter a book title", text_color="red")
            self.title_entry.focus()
            return False
        
        if not author:
            self.status_label.configure(text="❌ Please enter author name", text_color="red")
            self.author_entry.focus()
            return False
        
        # Success feedback
        self.status_label.configure(text="✅ All fields validated successfully", text_color="green")
        return True
    
    def show_error(self, message: str):
        """Show error message"""
        error_dialog = ctk.CTkToplevel(self)
        error_dialog.title("Error")
        error_dialog.geometry("300x150")
        error_dialog.resizable(False, False)
        error_dialog.transient(self)
        error_dialog.grab_set()
        
        # Center error dialog
        error_dialog.update_idletasks()
        x = self.winfo_x() + (self.winfo_width() // 2) - 150
        y = self.winfo_y() + (self.winfo_height() // 2) - 75
        error_dialog.geometry(f"300x150+{x}+{y}")
        
        frame = ctk.CTkFrame(error_dialog)
        frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(frame, text=message, wraplength=250).pack(expand=True)
        
        ctk.CTkButton(frame, text="OK", command=error_dialog.destroy).pack(pady=10)
    
    def get_form_data(self) -> dict:
        """Get form data as dictionary"""
        return {
            'title': self.title_entry.get().strip(),
            'subtitle': self.subtitle_entry.get().strip(),
            'author_name': self.author_entry.get().strip(),
            'description': self.description_text.get("1.0", "end-1c").strip(),
            'input_language': self.input_language_var.get(),
            'output_language': self.output_language_var.get()
        }
    
    def save_action(self):
        """Handle save button click"""
        print("Save button clicked")  # Debug
        try:
            # Update button to show processing
            self.save_button.configure(text="⏳ Creating...", state="disabled")
            self.cancel_button.configure(state="disabled")
            self.update()  # Force UI update
            
            if self.validate_form():
                data = self.get_form_data()
                print(f"Form data: {data}")  # Debug
                if self.callback:
                    print("Calling callback...")  # Debug
                    self.callback(data)
                    print("Callback completed")  # Debug
                self.destroy()
            else:
                print("Form validation failed")  # Debug
                # Re-enable buttons
                self.save_button.configure(
                    text="✓ CREATE BOOK" if not self.book_data else "✓ SAVE CHANGES", 
                    state="normal"
                )
                self.cancel_button.configure(state="normal")
        except Exception as e:
            print(f"Error in save_action: {e}")
            self.status_label.configure(text=f"❌ Error: {str(e)}", text_color="red")
            # Re-enable buttons
            self.save_button.configure(
                text="✓ CREATE BOOK" if not self.book_data else "✓ SAVE CHANGES", 
                state="normal"
            )
            self.cancel_button.configure(state="normal")
    
    def cancel_action(self):
        """Handle cancel button click"""
        print("Cancel button clicked")  # Debug
        self.destroy()

class ChapterDialog(ctk.CTkToplevel):
    """Dialog for creating or editing chapters"""
    
    def __init__(self, parent, title="New Chapter", chapter_name="", callback: Callable = None):
        super().__init__(parent)
        self.callback = callback
        
        # Configure window
        self.title(title)
        self.geometry("400x200")
        self.resizable(False, False)
        
        # Make modal
        self.transient(parent)
        self.grab_set()
        
        # Center window
        self.center_window()
        
        # Create form
        self.create_form(chapter_name)
    
    def center_window(self):
        """Center the window on screen"""
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (400 // 2)
        y = (self.winfo_screenheight() // 2) - (200 // 2)
        self.geometry(f"400x200+{x}+{y}")
    
    def create_form(self, chapter_name: str):
        """Create the form elements"""
        # Main frame
        main_frame = ctk.CTkFrame(self)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Title
        title_label = ctk.CTkLabel(main_frame, text="Chapter Details", 
                                  font=ctk.CTkFont(size=16, weight="bold"))
        title_label.pack(pady=(10, 20))
        
        # Chapter Name
        ctk.CTkLabel(main_frame, text="Chapter Title *").pack(anchor="w", padx=20)
        self.name_entry = ctk.CTkEntry(main_frame, placeholder_text="Enter chapter title")
        self.name_entry.pack(fill="x", padx=20, pady=(5, 20))
        
        if chapter_name:
            self.name_entry.insert(0, chapter_name)
        
        # Buttons
        button_frame = ctk.CTkFrame(main_frame)
        button_frame.pack(fill="x", padx=20, pady=(0, 10))
        
        self.cancel_button = ctk.CTkButton(
            button_frame, 
            text="Cancel",
            command=self.destroy,
            fg_color="gray"
        )
        self.cancel_button.pack(side="right", padx=(10, 20), pady=10)
        
        self.save_button = ctk.CTkButton(
            button_frame, 
            text="Save",
            command=self.save_action
        )
        self.save_button.pack(side="right", pady=10)
    
    def save_action(self):
        """Handle save button click"""
        name = self.name_entry.get().strip()
        if not name:
            return
        
        if self.callback:
            self.callback(name)
        self.destroy()
