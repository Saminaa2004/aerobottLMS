# config.py
from datetime import timedelta

class Config:
    # Flask settings
    SECRET_KEY = 'your-secret-key-change-this-in-production-2024'
    
    # MongoDB settings
    MONGO_URI = 'mongodb+srv://arpana:aerobott@aerobott.w64qdg1.mongodb.net/lms_db?retryWrites=true&w=majority'
    
    # JWT settings
    JWT_SECRET_KEY = 'jwt-secret-key-change-this-in-production-2024'
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)  # Token expires in 24 hours
    JWT_TOKEN_LOCATION = ['headers']
    JWT_HEADER_NAME = 'Authorization'
    JWT_HEADER_TYPE = 'Bearer'
    
    # CORS settings
    CORS_HEADERS = 'Content-Type'
    
    # Flask settings
    JSON_SORT_KEYS = False
    JSONIFY_PRETTYPRINT_REGULAR = True