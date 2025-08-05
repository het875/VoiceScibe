import os
from datetime import datetime
from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from fpdf import FPDF
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from typing import Dict, List
from .database import BookDatabase

class BookExporter:
    """Export books to various formats"""
    
    def __init__(self, db: BookDatabase):
        self.db = db
        self.export_dir = "exports"
        os.makedirs(self.export_dir, exist_ok=True)
    
    def export_to_docx(self, book_id: int) -> str:
        """Export book to DOCX format"""
        book = self.db.get_book(book_id)
        if not book:
            raise ValueError("Book not found")
        
        # Create document
        doc = Document()
        
        # Add title page
        self._add_title_page_docx(doc, book)
        
        # Add chapters and pages
        chapters = self.db.get_chapters(book_id)
        
        for chapter in chapters:
            # Add chapter title
            chapter_heading = doc.add_heading(chapter['title'], level=1)
            chapter_heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
            
            # Add pages for this chapter
            pages = self.db.get_pages(book_id, chapter['id'])
            
            for page in pages:
                if page['content'].strip():
                    # Add page content
                    paragraph = doc.add_paragraph(page['content'])
                    
                    # Apply formatting if available
                    formatting = page.get('formatting', {})
                    if formatting.get('bold'):
                        paragraph.runs[0].bold = True
                    if formatting.get('italic'):
                        paragraph.runs[0].italic = True
                    if formatting.get('underline'):
                        paragraph.runs[0].underline = True
            
            # Add page break after each chapter
            doc.add_page_break()
        
        # Save document
        filename = f"{book['title'].replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
        filepath = os.path.join(self.export_dir, filename)
        doc.save(filepath)
        
        return filepath
    
    def export_to_pdf(self, book_id: int) -> str:
        """Export book to PDF format"""
        book = self.db.get_book(book_id)
        if not book:
            raise ValueError("Book not found")
        
        # Create PDF document
        filename = f"{book['title'].replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        filepath = os.path.join(self.export_dir, filename)
        
        doc = SimpleDocTemplate(filepath, pagesize=A4)
        story = []
        styles = getSampleStyleSheet()
        
        # Create custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Title'],
            fontSize=24,
            spaceAfter=30,
            alignment=1  # Center
        )
        
        subtitle_style = ParagraphStyle(
            'CustomSubtitle',
            parent=styles['Normal'],
            fontSize=16,
            spaceAfter=20,
            alignment=1  # Center
        )
        
        chapter_style = ParagraphStyle(
            'CustomChapter',
            parent=styles['Heading1'],
            fontSize=18,
            spaceAfter=20,
            spaceBefore=20,
            alignment=1  # Center
        )
        
        # Add title page
        story.append(Paragraph(book['title'], title_style))
        if book['subtitle']:
            story.append(Paragraph(book['subtitle'], subtitle_style))
        story.append(Spacer(1, 20))
        story.append(Paragraph(f"By: {book['author_name']}", subtitle_style))
        story.append(Spacer(1, 40))
        if book['description']:
            story.append(Paragraph(book['description'], styles['Normal']))
        story.append(PageBreak())
        
        # Add chapters and pages
        chapters = self.db.get_chapters(book_id)
        
        for chapter in chapters:
            # Add chapter title
            story.append(Paragraph(chapter['title'], chapter_style))
            story.append(Spacer(1, 20))
            
            # Add pages for this chapter
            pages = self.db.get_pages(book_id, chapter['id'])
            
            for page in pages:
                if page['content'].strip():
                    # Clean and add content
                    content = page['content'].replace('\n', '<br/>')
                    story.append(Paragraph(content, styles['Normal']))
                    story.append(Spacer(1, 12))
            
            # Add page break after each chapter
            story.append(PageBreak())
        
        # Build PDF
        doc.build(story)
        return filepath
    
    def export_to_txt(self, book_id: int) -> str:
        """Export book to plain text format"""
        book = self.db.get_book(book_id)
        if not book:
            raise ValueError("Book not found")
        
        # Create text content
        content = []
        content.append(f"Title: {book['title']}")
        if book['subtitle']:
            content.append(f"Subtitle: {book['subtitle']}")
        content.append(f"Author: {book['author_name']}")
        if book['description']:
            content.append(f"Description: {book['description']}")
        content.append(f"Language: {book['output_language']}")
        content.append(f"Created: {book['created_date']}")
        content.append("=" * 50)
        content.append("")
        
        # Add chapters and pages
        chapters = self.db.get_chapters(book_id)
        
        for chapter in chapters:
            content.append(f"\n{chapter['title']}")
            content.append("-" * len(chapter['title']))
            content.append("")
            
            # Add pages for this chapter
            pages = self.db.get_pages(book_id, chapter['id'])
            
            for page in pages:
                if page['content'].strip():
                    content.append(page['content'])
                    content.append("")
        
        # Save to file
        filename = f"{book['title'].replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        filepath = os.path.join(self.export_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write('\n'.join(content))
        
        return filepath
    
    def _add_title_page_docx(self, doc: Document, book: Dict):
        """Add title page to DOCX document"""
        # Title
        title = doc.add_heading(book['title'], 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Subtitle
        if book['subtitle']:
            subtitle = doc.add_heading(book['subtitle'], level=2)
            subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Author
        author = doc.add_paragraph(f"By: {book['author_name']}")
        author.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Description
        if book['description']:
            doc.add_paragraph("")
            desc = doc.add_paragraph(book['description'])
            desc.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        
        # Metadata
        doc.add_paragraph("")
        doc.add_paragraph("")
        meta = doc.add_paragraph(f"Language: {book['output_language']}")
        meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        created = doc.add_paragraph(f"Created: {book['created_date'][:10]}")
        created.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Page break
        doc.add_page_break()
    
    def get_export_formats(self) -> List[str]:
        """Get list of supported export formats"""
        return ["DOCX", "PDF", "TXT"]
    
    def export_book(self, book_id: int, format_type: str) -> str:
        """Export book in specified format"""
        format_type = format_type.upper()
        
        if format_type == "DOCX":
            return self.export_to_docx(book_id)
        elif format_type == "PDF":
            return self.export_to_pdf(book_id)
        elif format_type == "TXT":
            return self.export_to_txt(book_id)
        else:
            raise ValueError(f"Unsupported export format: {format_type}")
    
    def get_export_directory(self) -> str:
        """Get the export directory path"""
        return os.path.abspath(self.export_dir)
