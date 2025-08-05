import sqlite3
import json
import os
from datetime import datetime
from typing import Dict, List, Optional, Tuple

class BookDatabase:
    """Database manager for VoiceScribe books"""
    
    def __init__(self, db_path: str = "data/books.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize database with required tables"""
        # Ensure data directory exists
        db_dir = os.path.dirname(self.db_path)
        if db_dir:  # Only create directory if there is one
            os.makedirs(db_dir, exist_ok=True)
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Books table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    subtitle TEXT,
                    author_name TEXT NOT NULL,
                    description TEXT,
                    input_language TEXT NOT NULL,
                    output_language TEXT NOT NULL,
                    created_date TEXT NOT NULL,
                    modified_date TEXT NOT NULL,
                    total_pages INTEGER DEFAULT 0,
                    metadata TEXT
                )
            ''')
            
            # Chapters table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS chapters (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    book_id INTEGER NOT NULL,
                    chapter_number INTEGER NOT NULL,
                    title TEXT NOT NULL,
                    created_date TEXT NOT NULL,
                    FOREIGN KEY (book_id) REFERENCES books (id)
                )
            ''')
            
            # Pages table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS pages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    book_id INTEGER NOT NULL,
                    chapter_id INTEGER,
                    page_number INTEGER NOT NULL,
                    content TEXT,
                    formatting TEXT,
                    created_date TEXT NOT NULL,
                    modified_date TEXT NOT NULL,
                    FOREIGN KEY (book_id) REFERENCES books (id),
                    FOREIGN KEY (chapter_id) REFERENCES chapters (id)
                )
            ''')
            
            conn.commit()
    
    def create_book(self, title: str, author_name: str, input_language: str, 
                   output_language: str, subtitle: str = "", description: str = "") -> int:
        """Create a new book and return its ID"""
        current_time = datetime.now().isoformat()
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO books (title, subtitle, author_name, description, 
                                 input_language, output_language, created_date, modified_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (title, subtitle, author_name, description, input_language, 
                  output_language, current_time, current_time))
            
            book_id = cursor.lastrowid
            
            # Create default first chapter
            cursor.execute('''
                INSERT INTO chapters (book_id, chapter_number, title, created_date)
                VALUES (?, 1, 'Chapter 1', ?)
            ''', (book_id, current_time))
            
            # Create first page
            chapter_id = cursor.lastrowid
            cursor.execute('''
                INSERT INTO pages (book_id, chapter_id, page_number, content, 
                                 formatting, created_date, modified_date)
                VALUES (?, ?, 1, '', '{}', ?, ?)
            ''', (book_id, chapter_id, current_time, current_time))
            
            conn.commit()
            return book_id
    
    def get_book(self, book_id: int) -> Optional[Dict]:
        """Get book information by ID"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM books WHERE id = ?', (book_id,))
            row = cursor.fetchone()
            
            if row:
                columns = [desc[0] for desc in cursor.description]
                return dict(zip(columns, row))
            return None
    
    def get_all_books(self) -> List[Dict]:
        """Get all books"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM books ORDER BY modified_date DESC')
            rows = cursor.fetchall()
            
            columns = [desc[0] for desc in cursor.description]
            return [dict(zip(columns, row)) for row in rows]
    
    def update_book(self, book_id: int, **kwargs):
        """Update book information"""
        if not kwargs:
            return
        
        current_time = datetime.now().isoformat()
        kwargs['modified_date'] = current_time
        
        fields = ', '.join([f"{k} = ?" for k in kwargs.keys()])
        values = list(kwargs.values()) + [book_id]
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(f'UPDATE books SET {fields} WHERE id = ?', values)
            conn.commit()
    
    def delete_book(self, book_id: int):
        """Delete a book and all its related data"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM pages WHERE book_id = ?', (book_id,))
            cursor.execute('DELETE FROM chapters WHERE book_id = ?', (book_id,))
            cursor.execute('DELETE FROM books WHERE id = ?', (book_id,))
            conn.commit()
    
    def create_chapter(self, book_id: int, title: str) -> int:
        """Create a new chapter"""
        current_time = datetime.now().isoformat()
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Get next chapter number
            cursor.execute('SELECT MAX(chapter_number) FROM chapters WHERE book_id = ?', (book_id,))
            max_chapter = cursor.fetchone()[0] or 0
            chapter_number = max_chapter + 1
            
            cursor.execute('''
                INSERT INTO chapters (book_id, chapter_number, title, created_date)
                VALUES (?, ?, ?, ?)
            ''', (book_id, chapter_number, title, current_time))
            
            conn.commit()
            return cursor.lastrowid
    
    def get_chapters(self, book_id: int) -> List[Dict]:
        """Get all chapters for a book"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM chapters WHERE book_id = ? ORDER BY chapter_number
            ''', (book_id,))
            rows = cursor.fetchall()
            
            columns = [desc[0] for desc in cursor.description]
            return [dict(zip(columns, row)) for row in rows]
    
    def update_chapter(self, chapter_id: int, title: str):
        """Update chapter title"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('UPDATE chapters SET title = ? WHERE id = ?', (title, chapter_id))
            conn.commit()
    
    def delete_chapter(self, chapter_id: int):
        """Delete a chapter and its pages"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM pages WHERE chapter_id = ?', (chapter_id,))
            cursor.execute('DELETE FROM chapters WHERE id = ?', (chapter_id,))
            conn.commit()
    
    def save_page(self, book_id: int, chapter_id: int, page_number: int, 
                  content: str, formatting: Dict = None):
        """Save page content"""
        if formatting is None:
            formatting = {}
        
        current_time = datetime.now().isoformat()
        formatting_json = json.dumps(formatting)
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Check if page exists
            cursor.execute('''
                SELECT id FROM pages WHERE book_id = ? AND chapter_id = ? AND page_number = ?
            ''', (book_id, chapter_id, page_number))
            
            if cursor.fetchone():
                # Update existing page
                cursor.execute('''
                    UPDATE pages SET content = ?, formatting = ?, modified_date = ?
                    WHERE book_id = ? AND chapter_id = ? AND page_number = ?
                ''', (content, formatting_json, current_time, book_id, chapter_id, page_number))
            else:
                # Create new page
                cursor.execute('''
                    INSERT INTO pages (book_id, chapter_id, page_number, content, 
                                     formatting, created_date, modified_date)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                ''', (book_id, chapter_id, page_number, content, formatting_json, 
                      current_time, current_time))
            
            # Update total pages in book
            cursor.execute('''
                SELECT MAX(page_number) FROM pages WHERE book_id = ?
            ''', (book_id,))
            max_page = cursor.fetchone()[0] or 0
            
            cursor.execute('UPDATE books SET total_pages = ?, modified_date = ? WHERE id = ?', 
                         (max_page, current_time, book_id))
            
            conn.commit()
    
    def get_page(self, book_id: int, chapter_id: int, page_number: int) -> Optional[Dict]:
        """Get page content"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM pages WHERE book_id = ? AND chapter_id = ? AND page_number = ?
            ''', (book_id, chapter_id, page_number))
            row = cursor.fetchone()
            
            if row:
                columns = [desc[0] for desc in cursor.description]
                page_data = dict(zip(columns, row))
                # Parse formatting JSON
                try:
                    page_data['formatting'] = json.loads(page_data['formatting'])
                except:
                    page_data['formatting'] = {}
                return page_data
            return None
    
    def get_pages(self, book_id: int, chapter_id: int = None) -> List[Dict]:
        """Get all pages for a book or chapter"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            if chapter_id:
                cursor.execute('''
                    SELECT * FROM pages WHERE book_id = ? AND chapter_id = ? ORDER BY page_number
                ''', (book_id, chapter_id))
            else:
                cursor.execute('''
                    SELECT * FROM pages WHERE book_id = ? ORDER BY page_number
                ''', (book_id,))
            
            rows = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]
            pages = []
            
            for row in rows:
                page_data = dict(zip(columns, row))
                try:
                    page_data['formatting'] = json.loads(page_data['formatting'])
                except:
                    page_data['formatting'] = {}
                pages.append(page_data)
            
            return pages
