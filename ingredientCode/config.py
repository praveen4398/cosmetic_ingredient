# Configuration file for Ingredient Inspector

import os

class Config:
    """Base configuration"""
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Upload settings
    UPLOAD_FOLDER = 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'bmp'}
    
    # Database settings
    DATABASE_NAME = 'ingredient_history.db'
    
    # Tesseract settings
    TESSERACT_CMD = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    
    # AI Model settings
    EMBEDDING_MODEL = 'all-MiniLM-L6-v2'
    GEMINI_MODEL = 'gemini-1.5-flash'
    
    # Similarity threshold for ingredient matching
    SIMILARITY_THRESHOLD = 0.8
    
    # API Keys (Should be set via environment variables in production)
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY') or 'YOUR_API_KEY_HERE'
    
    # Excel file path
    HARMFUL_INGREDIENTS_FILE = 'harmful_ingredients.xlsx'

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    # In production, ensure all API keys are set via environment variables

class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
