from typing import Optional
import logging
from google.cloud import translate_v2 as translate

from app.core.config import settings

logger = logging.getLogger(__name__)

class TranslationService:
    def __init__(self):
        self.translate_client = None
        
        # Initialize Google Cloud Translation client if credentials are available
        if settings.GOOGLE_APPLICATION_CREDENTIALS and settings.GOOGLE_CLOUD_PROJECT_ID:
            try:
                import os
                os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = settings.GOOGLE_APPLICATION_CREDENTIALS
                self.translate_client = translate.Client()
                logger.info("Google Cloud Translation client initialized")
            except Exception as e:
                logger.warning(f"Failed to initialize Google Cloud Translation: {e}")
        else:
            logger.info("Google Cloud Translation not configured, using mock translation")

    async def translate_text(
        self, 
        text: str, 
        target_language: str, 
        source_language: Optional[str] = None
    ) -> str:
        """Translate text to target language"""
        
        if not text or target_language == source_language:
            return text
        
        try:
            if self.translate_client:
                # Use Google Cloud Translation
                result = self.translate_client.translate(
                    text,
                    target_language=target_language,
                    source_language=source_language
                )
                return result['translatedText']
            else:
                # Mock translation for development
                return await self._mock_translate(text, target_language, source_language)
                
        except Exception as e:
            logger.error(f"Translation error: {e}")
            return text  # Return original text if translation fails

    async def _mock_translate(
        self, 
        text: str, 
        target_language: str, 
        source_language: Optional[str]
    ) -> str:
        """Mock translation for development/testing"""
        
        # Simple mock responses for demonstration
        mock_translations = {
            "hi": {  # Hindi
                "Hello": "नमस्ते",
                "Thank you": "धन्यवाद",
                "Environmental Protection": "पर्यावरण संरक्षण",
                "Pollution Control": "प्रदूषण नियंत्रण",
                "Water": "पानी",
                "Air": "हवा",
                "Waste": "कचरा",
                "Forest": "जंगल",
                "Wildlife": "वन्यजीव"
            },
            "bn": {  # Bengali
                "Hello": "হ্যালো",
                "Thank you": "ধন্যবাদ",
                "Environmental Protection": "পরিবেশ সংরক্ষণ",
                "Pollution Control": "দূষণ নিয়ন্ত্রণ"
            },
            "ta": {  # Tamil
                "Hello": "வணக்கம்",
                "Thank you": "நன்றி",
                "Environmental Protection": "சுற்றுச்சூழல் பாதுகாப்பு"
            }
        }
        
        # Check if we have a direct translation
        if target_language in mock_translations:
            for key, value in mock_translations[target_language].items():
                if key.lower() in text.lower():
                    text = text.replace(key, value)
        
        # For longer texts, add a translation notice
        if len(text) > 50:
            translation_notice = {
                "hi": "[हिंदी में अनुवादित]",
                "bn": "[বাংলায় অনুবাদিত]", 
                "ta": "[தமிழில் மொழிபெயர்க்கப்பட்டது]",
                "te": "[తెలుగులో అనువదించబడింది]",
                "mr": "[मराठीत भाषांतरित]",
                "gu": "[ગુજરાતીમાં અનુવાદિત]",
                "kn": "[ಕನ್ನಡದಲ್ಲಿ ಅನುವಾದಿಸಲಾಗಿದೆ]",
                "ml": "[മലയാളത്തിൽ വിവർത്തനം ചെയ്തു]",
                "pa": "[ਪੰਜਾਬੀ ਵਿੱਚ ਅਨੁਵਾਦਿਤ]"
            }
            
            notice = translation_notice.get(target_language, f"[Translated to {target_language}]")
            text = f"{notice} {text}"
        
        return text

    def detect_language(self, text: str) -> str:
        """Detect the language of the given text"""
        
        if self.translate_client:
            try:
                result = self.translate_client.detect_language(text)
                return result['language']
            except Exception as e:
                logger.error(f"Language detection error: {e}")
        
        # Simple mock language detection
        # Check for common patterns in Indian languages
        hindi_patterns = ['है', 'की', 'का', 'के', 'में', 'से', 'को', 'ने']
        bengali_patterns = ['এর', 'এই', 'সে', 'তে', 'না', 'কি', 'যে']
        tamil_patterns = ['என்', 'இல்', 'அது', 'இந்த', 'ஒரு', 'என்ன']
        
        text_lower = text.lower()
        
        if any(pattern in text for pattern in hindi_patterns):
            return 'hi'
        elif any(pattern in text for pattern in bengali_patterns):
            return 'bn'
        elif any(pattern in text for pattern in tamil_patterns):
            return 'ta'
        else:
            return 'en'  # Default to English

    def get_supported_languages(self) -> dict:
        """Get list of supported languages"""
        return {
            'en': 'English',
            'hi': 'Hindi (हिन्दी)',
            'bn': 'Bengali (বাংলা)',
            'ta': 'Tamil (தமிழ்)',
            'te': 'Telugu (తెలుగు)',
            'mr': 'Marathi (मराठी)',
            'gu': 'Gujarati (ગુજરાતી)',
            'kn': 'Kannada (ಕನ್ನಡ)',
            'ml': 'Malayalam (മലയാളം)',
            'pa': 'Punjabi (ਪੰਜਾਬੀ)'
        }
