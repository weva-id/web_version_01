import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-yang-sangat-rahasia'
    MAX_REQUESTS_PER_MINUTE = 10  # Rate limiting
    
class ProductionConfig(Config):
    DEBUG = False
    TESTING = False

class DevelopmentConfig(Config):
    DEBUG = True
    TESTING = True