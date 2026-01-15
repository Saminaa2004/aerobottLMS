from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from models.user_model import User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    """Login endpoint"""
    try:
        data = request.get_json()
        
        # Validate input
        if not data or not data.get('email') or not data.get('password'):
            return jsonify({'error': 'Email and password are required'}), 400
        
        email = data.get('email')
        password = data.get('password')
        
        # Find user in MongoDB
        user = User.find_by_email(current_app.mongo, email)
        
        if not user or not User.check_password(user['password_hash'], password):
            return jsonify({'error': 'Invalid email or password'}), 401
        
        # Create access token with user's MongoDB _id (IMPORTANT!)
        access_token = create_access_token(identity=str(user['_id']))
        
        return jsonify({
            'message': 'Login successful',
            'access_token': access_token,
            'user': {
                'email': user['email'],
                'id': str(user['_id'])
            }
        }), 200
        
    except Exception as e:
        print(f"Login error: {e}")
        return jsonify({'error': str(e)}), 500


@auth_bp.route('/register', methods=['POST'])
def register():
    """Register new user endpoint"""
    try:
        data = request.get_json()
        
        # Validate input
        if not data or not data.get('email') or not data.get('password'):
            return jsonify({'error': 'Email and password are required'}), 400
        
        email = data.get('email')
        password = data.get('password')
        
        # Check if user already exists
        if User.user_exists(current_app.mongo, email):
            return jsonify({'error': 'User already exists'}), 409
        
        # Create new user
        user_id = User.create_user(current_app.mongo, email, password)
        
        return jsonify({
            'message': 'User registered successfully',
            'user': {
                'email': email,
                'id': str(user_id)
            }
        }), 201
        
    except Exception as e:
        print(f"Registration error: {e}")
        return jsonify({'error': str(e)}), 500


@auth_bp.route('/verify', methods=['GET'])
@jwt_required()
def verify_token():
    """Verify JWT token endpoint"""
    try:
        # Get user ID from JWT token
        user_id = get_jwt_identity()
        
        # Find user by ID
        from bson import ObjectId
        user = current_app.mongo.db.users.find_one({'_id': ObjectId(user_id)})
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify({
            'message': 'Token is valid',
            'user': {
                'email': user['email'],
                'id': str(user['_id'])
            }
        }), 200
        
    except Exception as e:
        print(f"Token verification error: {e}")
        return jsonify({'error': str(e)}), 500


@auth_bp.route('/protected', methods=['GET'])
@jwt_required()
def protected():
    """Example protected route"""
    current_user_id = get_jwt_identity()
    return jsonify({
        'message': f'Hello! This is a protected route.',
        'user_id': current_user_id
    }), 200


@auth_bp.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    try:
        # Test MongoDB connection
        current_app.mongo.db.command('ping')
        return jsonify({
            'status': 'Server is running',
            'database': 'Connected to MongoDB'
        }), 200
    except Exception as e:
        return jsonify({
            'status': 'Server is running',
            'database': f'MongoDB connection error: {str(e)}'
        }), 500