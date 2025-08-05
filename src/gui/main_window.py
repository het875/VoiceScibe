import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime
from typing import List, Dict
from ..core.database import BookDatabase
from ..utils.language_config import get_language_list
from .dialogs import BookDetailsDialog
from .editor import VoiceScribeEditor

class MainWindow(ctk.CTk):
    """Main application window for VoiceScribe"""
    
    def __init__(self):
        super().__init__()
        
        # Configure window
        self.title("VoiceScribe - Multilingual Voice-to-Text Book Writer")
        self.geometry("1200x800")
        
        # Set appearance
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Initialize database
        self.db = BookDatabase()
        
        # Current state
        self.current_book_id = None
        self.editor_frame = None
        
        # Create main interface
        self.create_main_interface()
        
        # Load existing books
        self.refresh_book_list()
    
    def create_main_interface(self):
        """Create the main interface"""
        # Configure grid
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Left panel - Book library
        self.create_book_library()
        
        # Right panel - Welcome or Editor
        self.create_welcome_panel()
    
    def create_book_library(self):
        """Create the book library panel"""
        library_frame = ctk.CTkFrame(self, width=300)
        library_frame.grid(row=0, column=0, sticky="nsew", padx=(20, 10), pady=20)
        library_frame.grid_propagate(False)
        
        # Header
        header_frame = ctk.CTkFrame(library_frame)
        header_frame.pack(fill="x", padx=15, pady=(20, 15))
        
        title = ctk.CTkLabel(
            header_frame, 
            text="📚 My Books",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        title.pack(pady=15)
        
        # New book button
        new_book_btn = ctk.CTkButton(
            library_frame,
            text="+ Create New Book",
            command=self.create_new_book,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold")
        )
        new_book_btn.pack(fill="x", padx=15, pady=(0, 15))
        
        # Search/Filter
        search_frame = ctk.CTkFrame(library_frame)
        search_frame.pack(fill="x", padx=15, pady=(0, 15))
        
        self.search_entry = ctk.CTkEntry(
            search_frame,
            placeholder_text="Search books...",
            height=35
        )
        self.search_entry.pack(fill="x", padx=10, pady=10)
        self.search_entry.bind("<KeyRelease>", self.on_search_change)
        
        # Book list
        self.book_list_frame = ctk.CTkScrollableFrame(library_frame)
        self.book_list_frame.pack(fill="both", expand=True, padx=15, pady=(0, 20))
    
    def create_welcome_panel(self):
        """Create welcome panel when no book is selected"""
        self.main_panel = ctk.CTkFrame(self)
        self.main_panel.grid(row=0, column=1, sticky="nsew", padx=(10, 20), pady=20)
        
        # Welcome content
        welcome_frame = ctk.CTkFrame(self.main_panel)
        welcome_frame.pack(expand=True, fill="both")
        
        # Logo/Title
        title = ctk.CTkLabel(
            welcome_frame,
            text="🎤 VoiceScribe",
            font=ctk.CTkFont(size=48, weight="bold")
        )
        title.pack(pady=(100, 20))
        
        subtitle = ctk.CTkLabel(
            welcome_frame,
            text="Multilingual Voice-to-Text Book Writing Application",
            font=ctk.CTkFont(size=18)
        )
        subtitle.pack(pady=(0, 40))
        
        # Features
        features_frame = ctk.CTkFrame(welcome_frame)
        features_frame.pack(pady=20)
        
        features_title = ctk.CTkLabel(
            features_frame,
            text="Features",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        features_title.pack(pady=(20, 15))
        
        features = [
            "🎙️ Voice-to-text conversion in multiple languages",
            "📝 Write books using voice commands",
            "🌍 Support for 14+ Indian and international languages",
            "📜 Script conversion (e.g., Sanskrit to Gujarati)",
            "📖 Chapter and page management",
            "💾 Export to PDF, DOCX, and TXT formats",
            "🎨 Text formatting options"
        ]
        
        for feature in features:
            feature_label = ctk.CTkLabel(
                features_frame,
                text=feature,
                font=ctk.CTkFont(size=14),
                anchor="w"
            )
            feature_label.pack(anchor="w", padx=40, pady=5)
        
        # Quick start
        start_frame = ctk.CTkFrame(welcome_frame)
        start_frame.pack(pady=40)
        
        start_title = ctk.CTkLabel(
            start_frame,
            text="Get Started",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        start_title.pack(pady=(20, 15))
        
        start_btn = ctk.CTkButton(
            start_frame,
            text="Create Your First Book",
            command=self.create_new_book,
            height=50,
            width=200,
            font=ctk.CTkFont(size=16, weight="bold")
        )
        start_btn.pack(pady=(0, 20))
    
    def refresh_book_list(self):
        """Refresh the book list display"""
        # Clear existing items
        for widget in self.book_list_frame.winfo_children():
            widget.destroy()
        
        # Get books
        books = self.db.get_all_books()
        
        if not books:
            # Show empty state
            empty_label = ctk.CTkLabel(
                self.book_list_frame,
                text="No books yet.\nCreate your first book!",
                font=ctk.CTkFont(size=14),
                text_color="gray"
            )
            empty_label.pack(pady=50)
            return
        
        # Filter books based on search
        search_term = self.search_entry.get().lower() if hasattr(self, 'search_entry') else ""
        if search_term:
            books = [b for b in books if search_term in b['title'].lower() or 
                    search_term in b['author_name'].lower()]
        
        # Display books
        for book in books:
            self.create_book_item(book)
    
    def create_book_item(self, book: Dict):
        """Create a book item in the list"""
        book_frame = ctk.CTkFrame(self.book_list_frame)
        book_frame.pack(fill="x", pady=5)
        
        # Book info
        info_frame = ctk.CTkFrame(book_frame)
        info_frame.pack(fill="x", padx=10, pady=10)
        
        # Title
        title_label = ctk.CTkLabel(
            info_frame,
            text=book['title'],
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="w"
        )
        title_label.pack(anchor="w", padx=10, pady=(10, 2))
        
        # Author and language
        author_label = ctk.CTkLabel(
            info_frame,
            text=f"By: {book['author_name']}",
            font=ctk.CTkFont(size=12),
            anchor="w",
            text_color="gray"
        )
        author_label.pack(anchor="w", padx=10, pady=2)
        
        lang_label = ctk.CTkLabel(
            info_frame,
            text=f"Language: {book['output_language']}",
            font=ctk.CTkFont(size=11),
            anchor="w",
            text_color="gray"
        )
        lang_label.pack(anchor="w", padx=10, pady=2)
        
        # Stats
        stats_label = ctk.CTkLabel(
            info_frame,
            text=f"Pages: {book['total_pages']} | Modified: {book['modified_date'][:10]}",
            font=ctk.CTkFont(size=10),
            anchor="w",
            text_color="gray"
        )
        stats_label.pack(anchor="w", padx=10, pady=(2, 5))
        
        # Action buttons
        button_frame = ctk.CTkFrame(info_frame)
        button_frame.pack(fill="x", padx=10, pady=(5, 10))
        
        open_btn = ctk.CTkButton(
            button_frame,
            text="📖 Open",
            command=lambda: self.open_book(book['id']),
            width=80
        )
        open_btn.pack(side="left", padx=(0, 5))
        
        edit_btn = ctk.CTkButton(
            button_frame,
            text="✏️ Edit",
            command=lambda: self.edit_book(book),
            width=80,
            fg_color="orange"
        )
        edit_btn.pack(side="left", padx=5)
        
        delete_btn = ctk.CTkButton(
            button_frame,
            text="🗑️ Delete",
            command=lambda: self.delete_book(book['id']),
            width=80,
            fg_color="red"
        )
        delete_btn.pack(side="right")
    
    def on_search_change(self, event):
        """Handle search input change"""
        self.refresh_book_list()
    
    def create_new_book(self):
        """Open dialog to create new book"""
        print("Creating new book...")  # Debug
        def on_book_created(data):
            print(f"Book creation callback called with data: {data}")  # Debug
            try:
                book_id = self.db.create_book(**data)
                print(f"Book created with ID: {book_id}")  # Debug
                self.refresh_book_list()
                self.open_book(book_id)
            except Exception as e:
                print(f"Error creating book: {e}")
                messagebox.showerror("Error", f"Failed to create book: {str(e)}")
        
        try:
            dialog = BookDetailsDialog(self, "Create New Book", callback=on_book_created)
            print("Dialog created successfully")  # Debug
        except Exception as e:
            print(f"Error creating dialog: {e}")
            messagebox.showerror("Error", f"Failed to open dialog: {str(e)}")
    
    def edit_book(self, book: Dict):
        """Edit book details"""
        def on_book_updated(data):
            self.db.update_book(book['id'], **data)
            self.refresh_book_list()
            # If this book is currently open, update the editor
            if self.current_book_id == book['id'] and self.editor_frame:
                self.editor_frame.book_data = self.db.get_book(book['id'])
        
        BookDetailsDialog(self, "Edit Book Details", book, on_book_updated)
    
    def delete_book(self, book_id: int):
        """Delete a book"""
        book = self.db.get_book(book_id)
        if not book:
            return
        
        if messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete '{book['title']}'?\n\nThis action cannot be undone."
        ):
            self.db.delete_book(book_id)
            self.refresh_book_list()
            
            # If this book is currently open, close it
            if self.current_book_id == book_id:
                self.close_current_book()
    
    def open_book(self, book_id: int):
        """Open a book in the editor"""
        try:
            # Close current book if any
            if self.editor_frame:
                self.close_current_book()
            
            # Create editor
            self.current_book_id = book_id
            
            # Remove welcome panel
            self.main_panel.destroy()
            
            # Create editor panel
            self.main_panel = ctk.CTkFrame(self)
            self.main_panel.grid(row=0, column=1, sticky="nsew", padx=(10, 20), pady=20)
            
            # Add close button
            close_frame = ctk.CTkFrame(self.main_panel, height=50)
            close_frame.pack(fill="x", padx=10, pady=(10, 0))
            close_frame.pack_propagate(False)
            
            close_btn = ctk.CTkButton(
                close_frame,
                text="← Back to Library",
                command=self.close_current_book,
                fg_color="gray"
            )
            close_btn.pack(side="left", padx=10, pady=10)
            
            # Create editor
            self.editor_frame = VoiceScribeEditor(self.main_panel, book_id)
            self.editor_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open book: {str(e)}")
            self.close_current_book()
    
    def close_current_book(self):
        """Close the currently open book"""
        if self.editor_frame:
            # Save current page before closing
            try:
                self.editor_frame.save_current_page()
            except:
                pass
            
            self.editor_frame = None
        
        self.current_book_id = None
        
        # Remove editor panel
        self.main_panel.destroy()
        
        # Recreate welcome panel
        self.create_welcome_panel()
        
        # Refresh book list
        self.refresh_book_list()
    
    def on_closing(self):
        """Handle application closing"""
        if self.editor_frame:
            # Save current work
            try:
                self.editor_frame.save_current_page()
                self.editor_frame.stop_listening()
            except:
                pass
        
        self.destroy()

def main():
    """Main entry point"""
    app = MainWindow()
    app.protocol("WM_DELETE_WINDOW", app.on_closing)
    app.mainloop()

if __name__ == "__main__":
    main()
