# ===== config.py =====
import os
from datetime import timedelta

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'big-bang')
    MONGODB_URI = os.environ.get('MONGODB_URI', 
        'mongodb+srv://ganesh:Bigbang%402004@portfolio.ibwb3ld.mongodb.net/?retryWrites=true&w=majority&appName=Portfolio')
    DATABASE_NAME = 'portfolio_db'
    
    # Session configuration
    PERMANENT_SESSION_LIFETIME = timedelta(hours=24)
    
    # Admin credentials
    ADMIN_USERNAME = os.environ.get('ADMIN_USERNAME', 'toxezz')
    ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD', 'Bigbang@2004')
