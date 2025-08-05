import speech_recognition as sr
import threading
import queue
import time
from typing import Callable, Optional
from ..utils.language_config import get_speech_code

class VoiceRecognizer:
    """Voice recognition system for VoiceScribe"""
    
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.is_listening = False
        self.language = "en-US"
        self.callback_func = None
        self.error_callback = None
        self.listening_thread = None
        self.audio_queue = queue.Queue()
        
        # Adjust for ambient noise
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
    
    def set_language(self, language_name: str):
        """Set the language for speech recognition"""
        self.language = get_speech_code(language_name)
    
    def set_callback(self, callback: Callable[[str], None]):
        """Set callback function for recognized text"""
        self.callback_func = callback
    
    def set_error_callback(self, error_callback: Callable[[str], None]):
        """Set callback function for errors"""
        self.error_callback = error_callback
    
    def start_listening(self):
        """Start continuous listening"""
        if self.is_listening:
            return
        
        self.is_listening = True
        self.listening_thread = threading.Thread(target=self._listen_continuously)
        self.listening_thread.daemon = True
        self.listening_thread.start()
    
    def stop_listening(self):
        """Stop continuous listening"""
        self.is_listening = False
        if self.listening_thread:
            self.listening_thread.join(timeout=2)
    
    def _listen_continuously(self):
        """Internal method for continuous listening"""
        while self.is_listening:
            try:
                with self.microphone as source:
                    # Listen for audio with timeout
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=5)
                    
                if self.is_listening:  # Check if still listening
                    # Process audio in background
                    processing_thread = threading.Thread(
                        target=self._process_audio, 
                        args=(audio,)
                    )
                    processing_thread.daemon = True
                    processing_thread.start()
                    
            except sr.WaitTimeoutError:
                # Timeout is normal, continue listening
                continue
            except Exception as e:
                if self.error_callback:
                    self.error_callback(f"Listening error: {str(e)}")
                time.sleep(0.5)
    
    def _process_audio(self, audio):
        """Process audio and recognize speech"""
        try:
            # Use Google Speech Recognition
            text = self.recognizer.recognize_google(audio, language=self.language)
            
            if text and self.callback_func:
                self.callback_func(text)
                
        except sr.UnknownValueError:
            # Could not understand audio - this is normal, don't report
            pass
        except sr.RequestError as e:
            if self.error_callback:
                self.error_callback(f"Speech recognition error: {str(e)}")
        except Exception as e:
            if self.error_callback:
                self.error_callback(f"Processing error: {str(e)}")
    
    def listen_once(self) -> Optional[str]:
        """Listen for a single phrase and return the text"""
        try:
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
            
            text = self.recognizer.recognize_google(audio, language=self.language)
            return text
            
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            return None
        except sr.RequestError as e:
            if self.error_callback:
                self.error_callback(f"Speech recognition error: {str(e)}")
            return None
        except Exception as e:
            if self.error_callback:
                self.error_callback(f"Recognition error: {str(e)}")
            return None
    
    def is_microphone_available(self) -> bool:
        """Check if microphone is available"""
        try:
            with self.microphone as source:
                pass
            return True
        except:
            return False
    
    def get_available_microphones(self) -> list:
        """Get list of available microphones"""
        return sr.Microphone.list_microphone_names()
    
    def set_microphone(self, device_index: int):
        """Set specific microphone device"""
        try:
            self.microphone = sr.Microphone(device_index=device_index)
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
            return True
        except:
            return False
