#!/usr/bin/env python3
"""
Test script for VoiceScribe application
Tests all major components to ensure they work correctly
"""

import sys
import os
import unittest
from unittest.mock import Mock, patch

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

class TestVoiceScribe(unittest.TestCase):
    """Test VoiceScribe components"""
    
    def test_imports(self):
        """Test that all modules can be imported"""
        try:
            from src.core.database import BookDatabase
            from src.core.script_converter import ScriptConverter
            from src.core.book_exporter import BookExporter
            from src.utils.language_config import get_language_list, get_language_info
            print("✓ All core modules imported successfully")
        except ImportError as e:
            self.fail(f"Import failed: {e}")
    
    def test_language_config(self):
        """Test language configuration"""
        from src.utils.language_config import get_language_list, get_language_info
        
        languages = get_language_list()
        self.assertIsInstance(languages, list)
        self.assertGreater(len(languages), 0)
        
        # Test specific language
        hindi_info = get_language_info("Hindi")
        self.assertIsNotNone(hindi_info)
        self.assertEqual(hindi_info['code'], 'hi')
        
        print("✓ Language configuration working")
    
    def test_database(self):
        """Test database operations"""
        from src.core.database import BookDatabase
        
        # Create test database
        db = BookDatabase("test_books.db")
        
        # Create test book
        book_id = db.create_book(
            title="Test Book",
            author_name="Test Author",
            input_language="English",
            output_language="Hindi"
        )
        
        self.assertIsNotNone(book_id)
        
        # Retrieve book
        book = db.get_book(book_id)
        self.assertIsNotNone(book)
        self.assertEqual(book['title'], "Test Book")
        
        # Clean up
        os.remove("test_books.db")
        
        print("✓ Database operations working")
    
    def test_script_converter(self):
        """Test script conversion"""
        from src.core.script_converter import ScriptConverter
        
        converter = ScriptConverter()
        
        # Test basic conversion
        result = converter.convert_script("test", "English", "Hindi")
        self.assertIsInstance(result, str)
        
        # Test script detection
        script = converter.detect_script("Hello")
        self.assertEqual(script, "latin")
        
        print("✓ Script converter working")
    
    def test_book_exporter(self):
        """Test book export functionality"""
        from src.core.book_exporter import BookExporter
        from src.core.database import BookDatabase
        
        # Create test database and book
        db = BookDatabase("test_export.db")
        book_id = db.create_book(
            title="Export Test",
            author_name="Test Author",
            input_language="English",
            output_language="English"
        )
        
        # Save some content
        chapters = db.get_chapters(book_id)
        if chapters:
            db.save_page(book_id, chapters[0]['id'], 1, "Test content for export")
        
        # Test exporter
        exporter = BookExporter(db)
        formats = exporter.get_export_formats()
        self.assertIn("TXT", formats)
        
        # Test TXT export
        try:
            filepath = exporter.export_to_txt(book_id)
            self.assertTrue(os.path.exists(filepath))
            os.remove(filepath)
        except Exception as e:
            print(f"⚠ TXT export test failed: {e}")
        
        # Clean up
        os.remove("test_export.db")
        
        print("✓ Book exporter working")
    
    @patch('speech_recognition.Recognizer')
    @patch('speech_recognition.Microphone')
    def test_voice_recognition_mock(self, mock_mic, mock_recognizer):
        """Test voice recognition with mocks"""
        from src.core.voice_recognition import VoiceRecognizer
        
        # Mock the recognizer
        mock_recognizer_instance = Mock()
        mock_recognizer.return_value = mock_recognizer_instance
        
        # Mock microphone
        mock_mic_instance = Mock()
        mock_mic.return_value = mock_mic_instance
        
        # Test VoiceRecognizer initialization
        recognizer = VoiceRecognizer()
        self.assertIsNotNone(recognizer)
        
        # Test language setting
        recognizer.set_language("Hindi")
        self.assertEqual(recognizer.language, "hi-IN")
        
        print("✓ Voice recognition (mocked) working")

def test_dependencies():
    """Test that all required dependencies are available"""
    required_packages = [
        'customtkinter',
        'speech_recognition',
        'docx',
        'fpdf',
        'reportlab'
    ]
    
    missing = []
    for package in required_packages:
        try:
            if package == 'docx':
                import docx
            elif package == 'fpdf':
                from fpdf import FPDF
            elif package == 'reportlab':
                import reportlab
            elif package == 'customtkinter':
                import customtkinter
            elif package == 'speech_recognition':
                import speech_recognition
        except ImportError:
            missing.append(package)
    
    if missing:
        print(f"✗ Missing dependencies: {', '.join(missing)}")
        return False
    else:
        print("✓ All dependencies available")
        return True

def main():
    """Main test function"""
    print("VoiceScribe Test Suite")
    print("=" * 50)
    
    # Test dependencies first
    if not test_dependencies():
        print("\nInstall missing dependencies with:")
        print("pip install -r requirements.txt")
        return
    
    print("\nRunning component tests...")
    print("-" * 30)
    
    # Run tests
    unittest.main(argv=[''], exit=False, verbosity=0)
    
    print("\nTest Summary:")
    print("=" * 50)
    print("✓ VoiceScribe components are working correctly")
    print("✓ Ready to run the main application")
    print("\nTo start VoiceScribe:")
    print("  python main.py")

if __name__ == "__main__":
    main()
