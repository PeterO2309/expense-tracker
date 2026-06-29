import os
from datetime import timedelta

basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    """Base configuration class"""
    
    # Secret key for session management
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Database configuration
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'expense_tracker.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Session configuration
    PERMANENT_SESSION_LIFETIME = timedelta(days=7)
    SESSION_COOKIE_SECURE = False  # Set to True in production with HTTPS
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    
    # CORS configuration
    CORS_HEADERS = 'Content-Type'
    
    # Pagination
    ITEMS_PER_PAGE = 20
    
    # Default expense categories
    DEFAULT_CATEGORIES = [
        'Bills',
        'Utilities',
        'Mortgage/Rent',
        'Groceries',
        'Transportation',
        'Healthcare',
        'Insurance',
        'Savings',
        'Entertainment',
        'Dining Out',
        'Shopping',
        'Education',
        'Personal Care',
        'Debt Payment',
        'Other'
    ]
    
    # Supported currencies with their symbols
    SUPPORTED_CURRENCIES = {
        'USD': {'symbol': '$', 'name': 'US Dollar', 'code': 'USD'},
        'EUR': {'symbol': '€', 'name': 'Euro', 'code': 'EUR'},
        'GBP': {'symbol': '£', 'name': 'British Pound', 'code': 'GBP'},
        'JPY': {'symbol': '¥', 'name': 'Japanese Yen', 'code': 'JPY'},
        'CAD': {'symbol': 'C$', 'name': 'Canadian Dollar', 'code': 'CAD'},
        'AUD': {'symbol': 'A$', 'name': 'Australian Dollar', 'code': 'AUD'},
        'CHF': {'symbol': 'CHF', 'name': 'Swiss Franc', 'code': 'CHF'},
        'CNY': {'symbol': '¥', 'name': 'Chinese Yuan', 'code': 'CNY'},
        'INR': {'symbol': '₹', 'name': 'Indian Rupee', 'code': 'INR'},
        'NGN': {'symbol': '₦', 'name': 'Nigerian Naira', 'code': 'NGN'},
        'ZAR': {'symbol': 'R', 'name': 'South African Rand', 'code': 'ZAR'},
        'BRL': {'symbol': 'R$', 'name': 'Brazilian Real', 'code': 'BRL'},
        'MXN': {'symbol': 'Mex$', 'name': 'Mexican Peso', 'code': 'MXN'},
        'KRW': {'symbol': '₩', 'name': 'South Korean Won', 'code': 'KRW'},
        'SEK': {'symbol': 'kr', 'name': 'Swedish Krona', 'code': 'SEK'},
        'NOK': {'symbol': 'kr', 'name': 'Norwegian Krone', 'code': 'NOK'},
        'DKK': {'symbol': 'kr', 'name': 'Danish Krone', 'code': 'DKK'},
        'PLN': {'symbol': 'zł', 'name': 'Polish Zloty', 'code': 'PLN'},
        'TRY': {'symbol': '₺', 'name': 'Turkish Lira', 'code': 'TRY'},
        'RUB': {'symbol': '₽', 'name': 'Russian Ruble', 'code': 'RUB'},
    }
    
    # Default currency
    DEFAULT_CURRENCY = 'EUR'

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    SESSION_COOKIE_SECURE = True

class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

