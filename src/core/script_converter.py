from typing import Dict, Optional
from ..utils.language_config import get_script_type, SUPPORTED_LANGUAGES

class ScriptConverter:
    """Script conversion system for multilingual text"""
    
    def __init__(self):
        # Basic character mappings for common conversions
        self.char_mappings = {
            # Devanagari to Gujarati common characters
            'dev_to_guj': {
                'अ': 'અ', 'आ': 'આ', 'इ': 'ઇ', 'ई': 'ઈ', 'उ': 'ઉ', 'ऊ': 'ઊ',
                'ए': 'એ', 'ऐ': 'ઐ', 'ओ': 'ઓ', 'औ': 'ઔ',
                'क': 'ક', 'ख': 'ખ', 'ग': 'ગ', 'घ': 'ઘ', 'ङ': 'ઙ',
                'च': 'ચ', 'छ': 'છ', 'ज': 'જ', 'झ': 'ઝ', 'ञ': 'ઞ',
                'ट': 'ટ', 'ठ': 'ઠ', 'ड': 'ડ', 'ढ': 'ઢ', 'ण': 'ણ',
                'त': 'ત', 'थ': 'થ', 'द': 'દ', 'ध': 'ધ', 'न': 'ન',
                'प': 'પ', 'फ': 'ફ', 'ब': 'બ', 'भ': 'ભ', 'म': 'મ',
                'य': 'ય', 'र': 'ર', 'ल': 'લ', 'व': 'વ',
                'श': 'શ', 'ष': 'ષ', 'स': 'સ', 'ह': 'હ',
                '्': '્', 'ा': 'ા', 'ि': 'િ', 'ी': 'ી', 'ु': 'ુ', 'ू': 'ૂ',
                'े': 'ે', 'ै': 'ૈ', 'ो': 'ો', 'ौ': 'ૌ', '।': '।'
            }
        }
        
        # Add reverse mapping
        self.char_mappings['guj_to_dev'] = {v: k for k, v in self.char_mappings['dev_to_guj'].items()}
    
    def convert_script(self, text: str, from_language: str, to_language: str) -> str:
        """
        Convert text from one script to another
        This is NOT translation - it's script conversion
        For example: Sanskrit text in Devanagari script to Gujarati script
        """
        if not text.strip():
            return text
        
        from_script = get_script_type(from_language)
        to_script = get_script_type(to_language)
        
        # If scripts are the same, return original text
        if from_script == to_script:
            return text
        
        # Handle Latin script languages
        if from_script == 'latin' or to_script == 'latin':
            return text  # No conversion needed for Latin scripts
        
        # Convert between Indic scripts
        try:
            # For now, support basic Devanagari to Gujarati conversion
            if from_script == 'devanagari' and to_script == 'gujarati':
                return self._convert_using_mapping(text, 'dev_to_guj')
            elif from_script == 'gujarati' and to_script == 'devanagari':
                return self._convert_using_mapping(text, 'guj_to_dev')
            else:
                # For other script combinations, return original text
                # In a full implementation, you would add more mappings
                return text
        except Exception as e:
            print(f"Script conversion error: {e}")
            return text
    
    def _convert_using_mapping(self, text: str, mapping_key: str) -> str:
        """Convert text using character mapping"""
        if mapping_key not in self.char_mappings:
            return text
        
        mapping = self.char_mappings[mapping_key]
        converted = ""
        
        for char in text:
            converted += mapping.get(char, char)
        
        return converted
    
    def is_script_convertible(self, from_language: str, to_language: str) -> bool:
        """Check if script conversion is possible between two languages"""
        from_script = get_script_type(from_language)
        to_script = get_script_type(to_language)
        
        # Latin scripts don't need conversion
        if from_script == 'latin' or to_script == 'latin':
            return True
        
        # Check if we have mapping for this conversion
        if from_script == 'devanagari' and to_script == 'gujarati':
            return True
        elif from_script == 'gujarati' and to_script == 'devanagari':
            return True
        
        return False
    
    def get_sample_text(self, language: str) -> str:
        """Get sample text for testing script conversion"""
        samples = {
            'Sanskrit': 'वक्रतुण्ड महाकाय कोटिसूर्यसमप्रभ ।',
            'Hindi': 'नमस्ते, यह एक परीक्षण है।',
            'Gujarati': 'નમસ્તે, આ એક પરીક્ષણ છે.',
            'Marathi': 'नमस्कार, हे एक चाचणी आहे.',
            'Tamil': 'வணக்கம், இது ஒரு சோதனை.',
            'Telugu': 'నమస్కారం, ఇది ఒక పరీక్ష.',
            'Bengali': 'নমস্কার, এটি একটি পরীক্ষা।',
            'Malayalam': 'നമസ്കാരം, ഇത് ഒരു പരീക്ഷണമാണ്.',
            'Kannada': 'ನಮಸ್ಕಾರ, ಇದು ಒಂದು ಪರೀಕ್ಷೆ.',
            'Oriya': 'ନମସ୍କାର, ଏହା ଗୋଟିଏ ପରୀକ୍ଷା।',
            'Punjabi': 'ਸਤ ਸ੍ਰੀ ਅਕਾਲ, ਇਹ ਇੱਕ ਟੈਸਟ ਹੈ।',
            'Urdu': 'آداب، یہ ایک ٹیسٹ ہے۔',
            'English': 'Hello, this is a test.'
        }
        return samples.get(language, 'Sample text')
    
    def detect_script(self, text: str) -> str:
        """Detect the script of given text"""
        if not text.strip():
            return 'latin'
        
        # Check for different Unicode ranges
        for char in text:
            code = ord(char)
            
            # Devanagari
            if 0x0900 <= code <= 0x097F:
                return 'devanagari'
            # Gujarati
            elif 0x0A80 <= code <= 0x0AFF:
                return 'gujarati'
            # Gurmukhi (Punjabi)
            elif 0x0A00 <= code <= 0x0A7F:
                return 'gurmukhi'
            # Bengali/Assamese
            elif 0x0980 <= code <= 0x09FF:
                return 'bengali'
            # Tamil
            elif 0x0B80 <= code <= 0x0BFF:
                return 'tamil'
            # Telugu
            elif 0x0C00 <= code <= 0x0C7F:
                return 'telugu'
            # Malayalam
            elif 0x0D00 <= code <= 0x0D7F:
                return 'malayalam'
            # Kannada
            elif 0x0C80 <= code <= 0x0CFF:
                return 'kannada'
            # Oriya
            elif 0x0B00 <= code <= 0x0B7F:
                return 'oriya'
            # Arabic (for Urdu)
            elif 0x0600 <= code <= 0x06FF:
                return 'arabic'
        
        return 'latin'
    
    def format_text_for_display(self, text: str, language: str) -> str:
        """Format text for proper display in the given language"""
        script = get_script_type(language)
        
        # For right-to-left scripts like Arabic/Urdu
        if script == 'arabic':
            # Add proper RTL formatting
            return f"\u202E{text}\u202C"
        
        return text
    
    def get_font_suggestion(self, language: str) -> str:
        """Get recommended font for the language"""
        script = get_script_type(language)
        
        font_map = {
            'devanagari': 'Noto Sans Devanagari',
            'gujarati': 'Noto Sans Gujarati',
            'gurmukhi': 'Noto Sans Gurmukhi',
            'bengali': 'Noto Sans Bengali',
            'tamil': 'Noto Sans Tamil',
            'telugu': 'Noto Sans Telugu',
            'malayalam': 'Noto Sans Malayalam',
            'kannada': 'Noto Sans Kannada',
            'oriya': 'Noto Sans Oriya',
            'arabic': 'Noto Sans Arabic',
            'latin': 'Arial'
        }
        
        return font_map.get(script, 'Arial')
