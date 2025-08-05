# Language configuration for VoiceScribe
# Supported languages with their codes and script information

SUPPORTED_LANGUAGES = {
    "English": {
        "code": "en",
        "script": "latin",
        "speech_code": "en-US",
        "display_name": "English",
        "native_name": "English"
    },
    "Hindi": {
        "code": "hi",
        "script": "devanagari",
        "speech_code": "hi-IN",
        "display_name": "Hindi",
        "native_name": "हिन्दी"
    },
    "Gujarati": {
        "code": "gu",
        "script": "gujarati",
        "speech_code": "gu-IN",
        "display_name": "Gujarati",
        "native_name": "ગુજરાતી"
    },
    "Sanskrit": {
        "code": "sa",
        "script": "devanagari",
        "speech_code": "sa-IN",
        "display_name": "Sanskrit",
        "native_name": "संस्कृत"
    },
    "Marathi": {
        "code": "mr",
        "script": "devanagari",
        "speech_code": "mr-IN",
        "display_name": "Marathi",
        "native_name": "मराठी"
    },
    "Punjabi": {
        "code": "pa",
        "script": "gurmukhi",
        "speech_code": "pa-IN",
        "display_name": "Punjabi",
        "native_name": "ਪੰਜਾਬੀ"
    },
    "Urdu": {
        "code": "ur",
        "script": "arabic",
        "speech_code": "ur-IN",
        "display_name": "Urdu",
        "native_name": "اردو"
    },
    "Tamil": {
        "code": "ta",
        "script": "tamil",
        "speech_code": "ta-IN",
        "display_name": "Tamil",
        "native_name": "தமிழ்"
    },
    "Telugu": {
        "code": "te",
        "script": "telugu",
        "speech_code": "te-IN",
        "display_name": "Telugu",
        "native_name": "తెలుగు"
    },
    "Bengali": {
        "code": "bn",
        "script": "bengali",
        "speech_code": "bn-IN",
        "display_name": "Bengali",
        "native_name": "বাংলা"
    },
    "Malayalam": {
        "code": "ml",
        "script": "malayalam",
        "speech_code": "ml-IN",
        "display_name": "Malayalam",
        "native_name": "മലയാളം"
    },
    "Kannada": {
        "code": "kn",
        "script": "kannada",
        "speech_code": "kn-IN",
        "display_name": "Kannada",
        "native_name": "ಕನ್ನಡ"
    },
    "Oriya": {
        "code": "or",
        "script": "oriya",
        "speech_code": "or-IN",
        "display_name": "Oriya",
        "native_name": "ଓଡ଼ିଆ"
    },
    "Assamese": {
        "code": "as",
        "script": "bengali",
        "speech_code": "as-IN",
        "display_name": "Assamese",
        "native_name": "অসমীয়া"
    }
}

# Script conversion mappings
SCRIPT_MAPPINGS = {
    "devanagari": {
        "gujarati": "gujarati",
        "gurmukhi": "gurmukhi",
        "bengali": "bengali",
        "tamil": "tamil",
        "telugu": "telugu",
        "malayalam": "malayalam",
        "kannada": "kannada",
        "oriya": "oriya"
    }
}

def get_language_list():
    """Return list of supported language names"""
    return list(SUPPORTED_LANGUAGES.keys())

def get_language_info(language_name):
    """Get language information by name"""
    return SUPPORTED_LANGUAGES.get(language_name, None)

def get_speech_code(language_name):
    """Get speech recognition code for language"""
    lang_info = SUPPORTED_LANGUAGES.get(language_name)
    return lang_info["speech_code"] if lang_info else "en-US"

def get_script_type(language_name):
    """Get script type for language"""
    lang_info = SUPPORTED_LANGUAGES.get(language_name)
    return lang_info["script"] if lang_info else "latin"
