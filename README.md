# VoiceScribe - Multilingual Voice-to-Text Book Writing Application

## 🎤 Overview

VoiceScribe is a powerful desktop application that allows you to write books using voice input in multiple languages. The application supports voice recognition in one language and outputs text in the script of another language, enabling seamless multilingual book writing.

## ✨ Key Features

### 🌍 Multilingual Support
- **14+ Languages Supported**: English, Hindi, Gujarati, Sanskrit, Marathi, Punjabi, Urdu, Tamil, Telugu, Bengali, Malayalam, Kannada, Oriya, Assamese
- **Script Conversion**: Convert voice input from one language to text in another script (e.g., Sanskrit voice → Gujarati text)
- **No Translation**: Pure script conversion, not language translation

### 🎙️ Voice Features
- **Continuous Listening**: Start/stop voice recognition for hands-free writing
- **Single Phrase Recording**: Record one phrase at a time
- **Real-time Conversion**: Voice is instantly converted to text and inserted at cursor position
- **Language-specific Recognition**: Optimized recognition for each supported language

### 📖 Book Management
- **Complete Book Structure**: Title, subtitle, author, description, chapters, and pages
- **Chapter Management**: Create, edit, delete, and navigate between chapters
- **Page Navigation**: Easy page-by-page navigation with automatic saving
- **Book Library**: Organize and manage multiple books

### 📝 Writing Tools
- **Rich Text Editor**: Full-featured text editor with formatting options
- **Real-time Preview**: Live preview of your book content
- **Auto-save**: Automatic saving of your work
- **Text Formatting**: Bold, italic, underline (planned for future versions)

### 📤 Export Options
- **Multiple Formats**: Export to PDF, DOCX, and TXT
- **Professional Layout**: Well-formatted documents with title pages
- **Metadata Included**: Author, language, creation date included in exports

## 🔧 Installation

### Prerequisites
- Python 3.8 or higher
- Microphone (for voice input)
- Windows, macOS, or Linux

### Step 1: Clone or Download
```bash
git clone <repository-url>
cd VoiceScribe
```

### Step 2: Create Virtual Environment (Recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python main.py
```

## 🚀 Quick Start Guide

### Creating Your First Book

1. **Launch VoiceScribe**
   ```bash
   python main.py
   ```

2. **Create a New Book**
   - Click "Create New Book" or "+ Create New Book"
   - Fill in book details:
     - Title (required)
     - Subtitle (optional)
     - Author name (required)
     - Description (optional)
     - Voice Input Language (language you'll speak in)
     - Book Writing Language (script you want the text in)

3. **Start Writing**
   - Click "🎤 Start Listening" for continuous voice input
   - Or click "📝 Record Once" for single phrase recording
   - Speak clearly in your selected input language
   - Watch as your words appear in the selected output script

### Example Usage

**Scenario**: Writing a Sanskrit book in Gujarati script
- **Input Language**: Sanskrit
- **Output Language**: Gujarati
- **Voice Input**: "वक्रतुण्ड महाकाय कोटिसूर्यसमप्रभ"
- **Text Output**: "વક્રતુણ્ડ મહાકાય કોટિસૂર્યસમપ્રભ"

## 📁 Project Structure

```
VoiceScribe/
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── data/                  # Database and user data
├── exports/              # Exported books
├── assets/               # Application assets
└── src/
    ├── core/             # Core functionality
    │   ├── database.py          # Database management
    │   ├── voice_recognition.py # Voice recognition
    │   ├── script_converter.py  # Script conversion
    │   └── book_exporter.py     # Export functionality
    ├── gui/              # User interface
    │   ├── main_window.py       # Main application window
    │   ├── editor.py            # Book editor interface
    │   └── dialogs.py           # Dialog windows
    └── utils/            # Utilities
        └── language_config.py   # Language configuration
```

## 🎯 Usage Guide

### Voice Input
1. **Select Languages**: Choose your input (voice) and output (text) languages
2. **Start Listening**: Click the microphone button to begin voice recognition
3. **Speak Clearly**: Speak in your selected input language
4. **Stop Listening**: Click the stop button when finished

### Book Management
- **Chapters**: Create, edit, and delete chapters using the sidebar controls
- **Pages**: Navigate between pages using the arrow buttons
- **Saving**: Content is automatically saved when you change pages or chapters

### Exporting
1. Click "📤 Export Book" in the right panel
2. Select format (PDF, DOCX, or TXT)
3. Click "Export" to save the file

## 🌐 Supported Languages

| Language | Voice Code | Script | Example |
|----------|------------|--------|---------|
| English | en-US | Latin | Hello, this is a test |
| Hindi | hi-IN | Devanagari | नमस्ते, यह एक परीक्षण है |
| Gujarati | gu-IN | Gujarati | નમસ્તે, આ એક પરીક્ષણ છે |
| Sanskrit | sa-IN | Devanagari | वक्रतुण्ड महाकाय |
| Marathi | mr-IN | Devanagari | नमस्कार, हे एक चाचणी आहे |
| Punjabi | pa-IN | Gurmukhi | ਸਤ ਸ੍ਰੀ ਅਕਾਲ |
| Urdu | ur-IN | Arabic | آداب، یہ ایک ٹیسٹ ہے |
| Tamil | ta-IN | Tamil | வணக்கம், இது ஒரு சோதனை |
| Telugu | te-IN | Telugu | నమస్కారం, ఇది ఒక పరీక్ష |
| Bengali | bn-IN | Bengali | নমস্কার, এটি একটি পরীক্ষা |
| Malayalam | ml-IN | Malayalam | നമസ്കാരം, ഇത് ഒരു പരീക്ഷണമാണ് |
| Kannada | kn-IN | Kannada | ನಮಸ್ಕಾರ, ಇದು ಒಂದು ಪರೀಕ್ಷೆ |
| Oriya | or-IN | Oriya | ନମସ୍କାର, ଏହା ଗୋଟିଏ ପରୀକ୍ଷା |
| Assamese | as-IN | Bengali | অসমীয়া ভাষা |

## 🔧 Troubleshooting

### Common Issues

1. **Microphone Not Working**
   - Check microphone permissions
   - Ensure microphone is connected and working
   - Try running as administrator (Windows)

2. **Voice Recognition Not Accurate**
   - Speak clearly and slowly
   - Reduce background noise
   - Check internet connection (uses Google Speech Recognition)

3. **Script Conversion Issues**
   - Currently supports Devanagari ↔ Gujarati conversion
   - More script pairs will be added in future versions

4. **Export Fails**
   - Check write permissions in the exports directory
   - Ensure disk space is available

### Dependencies Issues

If you encounter import errors, install missing dependencies:

```bash
pip install customtkinter SpeechRecognition pyaudio python-docx fpdf2 reportlab
```

For PyAudio installation issues:
- Windows: Download wheel from https://www.lfd.uci.edu/~gohlke/pythonlibs/
- macOS: `brew install portaudio` then `pip install pyaudio`
- Linux: `sudo apt-get install python3-dev portaudio19-dev` then `pip install pyaudio`

## 🛠️ Technical Details

### Architecture
- **Frontend**: CustomTkinter (modern Tkinter UI)
- **Backend**: SQLite database for book storage
- **Voice Recognition**: Google Speech Recognition API
- **Script Conversion**: Custom character mapping system
- **Export**: python-docx, reportlab, fpdf2

### Database Schema
- **Books**: Title, author, languages, metadata
- **Chapters**: Chapter organization within books
- **Pages**: Individual page content and formatting

### Voice Recognition Flow
1. Capture audio from microphone
2. Send to Google Speech Recognition API
3. Receive text in input language
4. Convert script to output language
5. Insert at cursor position in editor

## 🚧 Future Enhancements

### Planned Features
- [ ] Enhanced text formatting (bold, italic, underline)
- [ ] Image insertion support
- [ ] More script conversion pairs
- [ ] Offline voice recognition option
- [ ] Voice commands for navigation
- [ ] Collaboration features
- [ ] Cloud storage integration
- [ ] Mobile app version

### Script Conversion Expansion
- [ ] All Devanagari-based scripts
- [ ] Tamil ↔ Other South Indian scripts
- [ ] Arabic ↔ Urdu proper support
- [ ] Roman transliteration support

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Setup
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📞 Support

For support, please:
1. Check the troubleshooting section
2. Open an issue on GitHub
3. Contact the development team

## 🙏 Acknowledgments

- Google Speech Recognition API for voice recognition
- CustomTkinter for modern UI components
- Python community for excellent libraries
- Contributors and testers

---

**VoiceScribe** - Empowering multilingual book writers with voice technology! 🎤📚
#   V o i c e S c i b e  
 