# app.py
from flask import Flask, jsonify
from flask_cors import CORS
from flask_pymongo import PyMongo
from flask_jwt_extended import JWTManager
from datetime import timedelta
from routes.auth_routes import auth_bp
from routes.category_routes import category_bp
from routes.content_routes import content_bp
from config import Config

app = Flask(__name__)

# Load configuration
app.config.from_object(Config)

# Initialize CORS with proper settings
CORS(app, resources={
    r"/api/*": {
        "origins": ["http://localhost:5173", "http://localhost:3000", "http://127.0.0.1:5173", "http://127.0.0.1:3000"],
        "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization"],
        "supports_credentials": True
    }
})

# Initialize extensions
mongo = PyMongo(app)
jwt = JWTManager(app)

# Make mongo available to routes
app.mongo = mongo

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(category_bp, url_prefix='/api')
app.register_blueprint(content_bp, url_prefix='/api')

# Root route for testing
@app.route('/')
def index():
    return jsonify({
        'status': 'Server is running',
        'message': 'Teacher LMS API',
        'version': '1.0.0'
    }), 200

# Health check endpoint
@app.route('/health')
def health_check():
    try:
        # Test MongoDB connection
        mongo.db.command('ping')
        return jsonify({
            'status': 'healthy',
            'database': 'connected',
            'message': 'Server is running properly'
        }), 200
    except Exception as e:
        return jsonify({
            'status': 'unhealthy',
            'database': 'disconnected',
            'error': str(e)
        }), 500

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Route not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

# Initialize database with default user
from models.user_model import init_db
with app.app_context():
    init_db(mongo)
    print("\n" + "="*50)
    print("✓ Server started successfully!")
    print("✓ Database initialized")
    print("="*50 + "\n")

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)