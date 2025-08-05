import customtkinter as ctk
from tkinter import messagebox, filedialog
import threading
import queue
from typing import Dict, List, Optional
from ..core.database import BookDatabase
from ..core.voice_recognition import VoiceRecognizer
from ..core.script_converter import ScriptConverter
from ..core.book_exporter import BookExporter
from ..utils.language_config import get_language_list
from .dialogs import BookDetailsDialog, ChapterDialog

class VoiceScribeEditor(ctk.CTkFrame):
    """Main editor interface for VoiceScribe"""
    
    def __init__(self, parent, book_id: int):
        super().__init__(parent)
        self.parent = parent
        self.book_id = book_id
        
        # Initialize core components
        self.db = BookDatabase()
        self.voice_recognizer = VoiceRecognizer()
        self.script_converter = ScriptConverter()
        self.exporter = BookExporter(self.db)
        
        # State variables
        self.current_chapter_id = None
        self.current_page = 1
        self.is_listening = False
        self.text_cursor_position = "1.0"
        
        # Load book data
        self.book_data = self.db.get_book(book_id)
        if not self.book_data:
            raise ValueError("Book not found")
        
        # Setup voice recognition
        self.voice_recognizer.set_language(self.book_data['input_language'])
        self.voice_recognizer.set_callback(self.on_voice_text_received)
        self.voice_recognizer.set_error_callback(self.on_voice_error)
        
        # Load chapters
        self.chapters = self.db.get_chapters(book_id)
        if self.chapters:
            self.current_chapter_id = self.chapters[0]['id']
        
        # Create UI
        self.create_ui()
        self.load_current_page()
        
        # Status update timer
        self.after(1000, self.update_status)
    
    def create_ui(self):
        """Create the main user interface"""
        # Configure grid
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Left sidebar
        self.create_sidebar()
        
        # Main editor area
        self.create_editor_area()
        
        # Right panel
        self.create_right_panel()
        
        # Bottom status bar
        self.create_status_bar()
    
    def create_sidebar(self):
        """Create left sidebar with navigation and controls"""
        sidebar = ctk.CTkFrame(self, width=250)
        sidebar.grid(row=0, column=0, rowspan=3, sticky="nsw", padx=(10, 5), pady=10)
        sidebar.grid_propagate(False)
        
        # Book title
        book_title = ctk.CTkLabel(
            sidebar, 
            text=self.book_data['title'],
            font=ctk.CTkFont(size=16, weight="bold"),
            wraplength=220
        )
        book_title.pack(pady=(20, 10), padx=10)
        
        # Language info
        lang_frame = ctk.CTkFrame(sidebar)
        lang_frame.pack(fill="x", padx=10, pady=(0, 20))
        
        ctk.CTkLabel(lang_frame, text="Voice Input:", 
                    font=ctk.CTkFont(size=12, weight="bold")).pack(pady=(10, 2))
        ctk.CTkLabel(lang_frame, text=self.book_data['input_language']).pack()
        
        ctk.CTkLabel(lang_frame, text="Writing Output:", 
                    font=ctk.CTkFont(size=12, weight="bold")).pack(pady=(10, 2))
        ctk.CTkLabel(lang_frame, text=self.book_data['output_language']).pack(pady=(0, 10))
        
        # Voice controls
        voice_frame = ctk.CTkFrame(sidebar)
        voice_frame.pack(fill="x", padx=10, pady=(0, 20))
        
        ctk.CTkLabel(voice_frame, text="Voice Control", 
                    font=ctk.CTkFont(size=14, weight="bold")).pack(pady=(15, 10))
        
        self.listen_button = ctk.CTkButton(
            voice_frame,
            text="🎤 Start Listening",
            command=self.toggle_listening,
            height=40
        )
        self.listen_button.pack(fill="x", padx=15, pady=(0, 10))
        
        self.record_once_button = ctk.CTkButton(
            voice_frame,
            text="📝 Record Once",
            command=self.record_once,
            fg_color="orange"
        )
        self.record_once_button.pack(fill="x", padx=15, pady=(0, 15))
        
        # Chapter management
        chapter_frame = ctk.CTkFrame(sidebar)
        chapter_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
        ctk.CTkLabel(chapter_frame, text="Chapters", 
                    font=ctk.CTkFont(size=14, weight="bold")).pack(pady=(15, 10))
        
        # Chapter buttons
        chapter_btn_frame = ctk.CTkFrame(chapter_frame)
        chapter_btn_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        ctk.CTkButton(
            chapter_btn_frame,
            text="+ New",
            command=self.new_chapter,
            width=70
        ).pack(side="left", padx=(0, 5))
        
        ctk.CTkButton(
            chapter_btn_frame,
            text="✏️ Edit",
            command=self.edit_chapter,
            width=70
        ).pack(side="left", padx=5)
        
        ctk.CTkButton(
            chapter_btn_frame,
            text="🗑️ Delete",
            command=self.delete_chapter,
            width=70,
            fg_color="red"
        ).pack(side="right")
        
        # Chapter list
        self.chapter_listbox = ctk.CTkScrollableFrame(chapter_frame, height=150)
        self.chapter_listbox.pack(fill="both", expand=True, padx=10, pady=(0, 15))
        
        self.update_chapter_list()
    
    def create_editor_area(self):
        """Create main text editor area"""
        editor_frame = ctk.CTkFrame(self)
        editor_frame.grid(row=0, column=1, rowspan=2, sticky="nsew", padx=5, pady=10)
        editor_frame.grid_columnconfigure(0, weight=1)
        editor_frame.grid_rowconfigure(1, weight=1)
        
        # Editor toolbar
        toolbar = ctk.CTkFrame(editor_frame, height=60)
        toolbar.grid(row=0, column=0, sticky="ew", padx=10, pady=(10, 5))
        toolbar.grid_propagate(False)
        
        # Formatting buttons
        format_frame = ctk.CTkFrame(toolbar)
        format_frame.pack(side="left", fill="y", padx=10, pady=10)
        
        self.bold_button = ctk.CTkButton(format_frame, text="B", width=30, 
                                        font=ctk.CTkFont(weight="bold"),
                                        command=self.toggle_bold)
        self.bold_button.pack(side="left", padx=2)
        
        self.italic_button = ctk.CTkButton(format_frame, text="I", width=30,
                                          font=ctk.CTkFont(slant="italic"),
                                          command=self.toggle_italic)
        self.italic_button.pack(side="left", padx=2)
        
        self.underline_button = ctk.CTkButton(format_frame, text="U", width=30,
                                             command=self.toggle_underline)
        self.underline_button.pack(side="left", padx=2)
        
        # Page controls
        page_frame = ctk.CTkFrame(toolbar)
        page_frame.pack(side="right", fill="y", padx=10, pady=10)
        
        ctk.CTkButton(page_frame, text="◀", width=30,
                     command=self.previous_page).pack(side="left", padx=2)
        
        self.page_label = ctk.CTkLabel(page_frame, text=f"Page {self.current_page}")
        self.page_label.pack(side="left", padx=10)
        
        ctk.CTkButton(page_frame, text="▶", width=30,
                     command=self.next_page).pack(side="left", padx=2)
        
        # Text editor
        self.text_editor = ctk.CTkTextbox(editor_frame, font=ctk.CTkFont(size=14))
        self.text_editor.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))
        
        # Bind events
        self.text_editor.bind("<KeyRelease>", self.on_text_change)
        self.text_editor.bind("<Button-1>", self.on_cursor_change)
        self.text_editor.bind("<KeyPress>", self.on_cursor_change)
    
    def create_right_panel(self):
        """Create right panel with book preview and controls"""
        right_panel = ctk.CTkFrame(self, width=200)
        right_panel.grid(row=0, column=2, rowspan=2, sticky="nsw", padx=(5, 10), pady=10)
        right_panel.grid_propagate(False)
        
        # Book preview
        preview_frame = ctk.CTkFrame(right_panel)
        preview_frame.pack(fill="both", expand=True, padx=10, pady=(20, 10))
        
        ctk.CTkLabel(preview_frame, text="Book Preview", 
                    font=ctk.CTkFont(size=14, weight="bold")).pack(pady=(15, 10))
        
        # Mini preview text
        self.preview_text = ctk.CTkTextbox(preview_frame, height=200, 
                                          font=ctk.CTkFont(size=10))
        self.preview_text.pack(fill="both", expand=True, padx=10, pady=(0, 15))
        
        # Book actions
        actions_frame = ctk.CTkFrame(right_panel)
        actions_frame.pack(fill="x", padx=10, pady=(0, 20))
        
        ctk.CTkLabel(actions_frame, text="Actions", 
                    font=ctk.CTkFont(size=14, weight="bold")).pack(pady=(15, 10))
        
        ctk.CTkButton(actions_frame, text="💾 Save Page",
                     command=self.save_page).pack(fill="x", padx=15, pady=2)
        
        ctk.CTkButton(actions_frame, text="🗑️ Clear Page",
                     command=self.clear_page).pack(fill="x", padx=15, pady=2)
        
        ctk.CTkButton(actions_frame, text="📖 Book Details",
                     command=self.edit_book_details).pack(fill="x", padx=15, pady=2)
        
        ctk.CTkButton(actions_frame, text="📤 Export Book",
                     command=self.export_book).pack(fill="x", padx=15, pady=(2, 15))
    
    def create_status_bar(self):
        """Create bottom status bar"""
        status_frame = ctk.CTkFrame(self, height=40)
        status_frame.grid(row=2, column=0, columnspan=3, sticky="ew", padx=10, pady=(0, 10))
        status_frame.grid_propagate(False)
        
        self.status_label = ctk.CTkLabel(status_frame, text="Ready")
        self.status_label.pack(side="left", padx=20, pady=10)
        
        self.voice_status_label = ctk.CTkLabel(status_frame, text="Voice: Ready")
        self.voice_status_label.pack(side="right", padx=20, pady=10)
    
    def update_chapter_list(self):
        """Update the chapter list display"""
        # Clear existing buttons
        for widget in self.chapter_listbox.winfo_children():
            widget.destroy()
        
        # Add chapter buttons
        for chapter in self.chapters:
            btn = ctk.CTkButton(
                self.chapter_listbox,
                text=chapter['title'],
                command=lambda c=chapter: self.select_chapter(c['id']),
                anchor="w"
            )
            btn.pack(fill="x", pady=2)
            
            # Highlight current chapter
            if chapter['id'] == self.current_chapter_id:
                btn.configure(fg_color="darkblue")
    
    def select_chapter(self, chapter_id: int):
        """Select a chapter"""
        self.save_current_page()
        self.current_chapter_id = chapter_id
        self.current_page = 1
        self.load_current_page()
        self.update_chapter_list()
    
    def toggle_listening(self):
        """Toggle voice listening on/off"""
        if self.is_listening:
            self.stop_listening()
        else:
            self.start_listening()
    
    def start_listening(self):
        """Start continuous voice listening"""
        if not self.voice_recognizer.is_microphone_available():
            messagebox.showerror("Error", "Microphone not available")
            return
        
        self.is_listening = True
        self.listen_button.configure(text="🔴 Stop Listening", fg_color="red")
        self.voice_status_label.configure(text="Voice: Listening...")
        self.voice_recognizer.start_listening()
    
    def stop_listening(self):
        """Stop voice listening"""
        self.is_listening = False
        self.listen_button.configure(text="🎤 Start Listening", fg_color=None)
        self.voice_status_label.configure(text="Voice: Ready")
        self.voice_recognizer.stop_listening()
    
    def record_once(self):
        """Record a single phrase"""
        if not self.voice_recognizer.is_microphone_available():
            messagebox.showerror("Error", "Microphone not available")
            return
        
        self.voice_status_label.configure(text="Voice: Recording...")
        
        # Run recognition in thread to avoid blocking UI
        def record_thread():
            text = self.voice_recognizer.listen_once()
            self.after(0, lambda: self.on_voice_text_received(text) if text else None)
            self.after(0, lambda: self.voice_status_label.configure(text="Voice: Ready"))
        
        threading.Thread(target=record_thread, daemon=True).start()
    
    def on_voice_text_received(self, text: str):
        """Handle received voice text"""
        if not text:
            return
        
        # Convert script if needed
        converted_text = self.script_converter.convert_script(
            text, 
            self.book_data['input_language'], 
            self.book_data['output_language']
        )
        
        # Insert text at cursor position
        current_pos = self.text_editor.index(ctk.INSERT)
        self.text_editor.insert(current_pos, converted_text + " ")
        
        # Update status
        self.status_label.configure(text=f"Added: {converted_text[:30]}...")
    
    def on_voice_error(self, error: str):
        """Handle voice recognition error"""
        self.status_label.configure(text=f"Voice Error: {error}")
    
    def on_text_change(self, event):
        """Handle text editor changes"""
        self.update_preview()
    
    def on_cursor_change(self, event):
        """Handle cursor position changes"""
        self.text_cursor_position = self.text_editor.index(ctk.INSERT)
    
    def update_preview(self):
        """Update the preview panel"""
        content = self.text_editor.get("1.0", "end-1c")
        preview = content[:500] + "..." if len(content) > 500 else content
        self.preview_text.delete("1.0", "end")
        self.preview_text.insert("1.0", preview)
    
    def load_current_page(self):
        """Load the current page content"""
        if not self.current_chapter_id:
            return
        
        page_data = self.db.get_page(self.book_id, self.current_chapter_id, self.current_page)
        
        self.text_editor.delete("1.0", "end")
        if page_data and page_data['content']:
            self.text_editor.insert("1.0", page_data['content'])
        
        self.page_label.configure(text=f"Page {self.current_page}")
        self.update_preview()
    
    def save_current_page(self):
        """Save the current page content"""
        if not self.current_chapter_id:
            return
        
        content = self.text_editor.get("1.0", "end-1c")
        self.db.save_page(self.book_id, self.current_chapter_id, self.current_page, content)
    
    def save_page(self):
        """Save page button handler"""
        self.save_current_page()
        self.status_label.configure(text="Page saved")
    
    def clear_page(self):
        """Clear current page"""
        if messagebox.askyesno("Confirm", "Clear the current page?"):
            self.text_editor.delete("1.0", "end")
    
    def previous_page(self):
        """Go to previous page"""
        if self.current_page > 1:
            self.save_current_page()
            self.current_page -= 1
            self.load_current_page()
    
    def next_page(self):
        """Go to next page"""
        self.save_current_page()
        self.current_page += 1
        self.load_current_page()
    
    def new_chapter(self):
        """Create new chapter"""
        def on_chapter_created(name):
            chapter_id = self.db.create_chapter(self.book_id, name)
            self.chapters = self.db.get_chapters(self.book_id)
            self.current_chapter_id = chapter_id
            self.current_page = 1
            self.update_chapter_list()
            self.load_current_page()
        
        ChapterDialog(self, "New Chapter", callback=on_chapter_created)
    
    def edit_chapter(self):
        """Edit current chapter"""
        if not self.current_chapter_id:
            return
        
        current_chapter = next((c for c in self.chapters if c['id'] == self.current_chapter_id), None)
        if not current_chapter:
            return
        
        def on_chapter_updated(name):
            self.db.update_chapter(self.current_chapter_id, name)
            self.chapters = self.db.get_chapters(self.book_id)
            self.update_chapter_list()
        
        ChapterDialog(self, "Edit Chapter", current_chapter['title'], on_chapter_updated)
    
    def delete_chapter(self):
        """Delete current chapter"""
        if not self.current_chapter_id or len(self.chapters) <= 1:
            messagebox.showwarning("Warning", "Cannot delete the only chapter")
            return
        
        if messagebox.askyesno("Confirm", "Delete this chapter and all its pages?"):
            self.db.delete_chapter(self.current_chapter_id)
            self.chapters = self.db.get_chapters(self.book_id)
            self.current_chapter_id = self.chapters[0]['id'] if self.chapters else None
            self.current_page = 1
            self.update_chapter_list()
            self.load_current_page()
    
    def edit_book_details(self):
        """Edit book details"""
        def on_book_updated(data):
            self.db.update_book(self.book_id, **data)
            self.book_data = self.db.get_book(self.book_id)
            # Update voice recognition language if changed
            self.voice_recognizer.set_language(self.book_data['input_language'])
        
        BookDetailsDialog(self, "Edit Book Details", self.book_data, on_book_updated)
    
    def export_book(self):
        """Export book to file"""
        formats = self.exporter.get_export_formats()
        
        # Create export dialog
        export_dialog = ctk.CTkToplevel(self)
        export_dialog.title("Export Book")
        export_dialog.geometry("300x200")
        export_dialog.resizable(False, False)
        export_dialog.transient(self)
        export_dialog.grab_set()
        
        # Center dialog
        export_dialog.update_idletasks()
        x = self.winfo_rootx() + (self.winfo_width() // 2) - 150
        y = self.winfo_rooty() + (self.winfo_height() // 2) - 100
        export_dialog.geometry(f"300x200+{x}+{y}")
        
        frame = ctk.CTkFrame(export_dialog)
        frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(frame, text="Select Export Format", 
                    font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(10, 20))
        
        format_var = ctk.StringVar(value=formats[0])
        format_menu = ctk.CTkOptionMenu(frame, values=formats, variable=format_var)
        format_menu.pack(fill="x", padx=20, pady=(0, 20))
        
        def do_export():
            try:
                filepath = self.exporter.export_book(self.book_id, format_var.get())
                export_dialog.destroy()
                messagebox.showinfo("Success", f"Book exported to:\n{filepath}")
            except Exception as e:
                messagebox.showerror("Error", f"Export failed:\n{str(e)}")
        
        button_frame = ctk.CTkFrame(frame)
        button_frame.pack(fill="x", padx=20)
        
        ctk.CTkButton(button_frame, text="Cancel", 
                     command=export_dialog.destroy,
                     fg_color="gray").pack(side="right", padx=(10, 0))
        
        ctk.CTkButton(button_frame, text="Export", 
                     command=do_export).pack(side="right")
    
    def toggle_bold(self):
        """Toggle bold formatting"""
        # This would implement text formatting in a full version
        pass
    
    def toggle_italic(self):
        """Toggle italic formatting"""
        # This would implement text formatting in a full version
        pass
    
    def toggle_underline(self):
        """Toggle underline formatting"""
        # This would implement text formatting in a full version
        pass
    
    def update_status(self):
        """Update status periodically"""
        # Update word count
        content = self.text_editor.get("1.0", "end-1c")
        word_count = len(content.split()) if content.strip() else 0
        
        total_pages = self.db.get_book(self.book_id)['total_pages']
        
        self.status_label.configure(
            text=f"Words: {word_count} | Pages: {total_pages} | Chapter: {self.current_page}"
        )
        
        # Schedule next update
        self.after(5000, self.update_status)
