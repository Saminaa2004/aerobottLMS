# routes/category_routes.py
from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.category_model import Category

category_bp = Blueprint('category', __name__)

@category_bp.route('/categories', methods=['POST'])
@jwt_required()
def create_category():
    """Create a new category"""
    try:
        data = request.get_json()
        
        if not data or not data.get('name'):
            return jsonify({'error': 'Category name is required'}), 400
        
        user_id = get_jwt_identity()
        mongo = current_app.mongo
        
        category = Category.create_category(mongo, data['name'], user_id)
        
        return jsonify({
            'message': 'Category created successfully',
            'category': {
                '_id': str(category['_id']),
                'name': category['name'],
                'created_at': category['created_at'].isoformat()
            }
        }), 201
        
    except Exception as e:
        print(f"Error creating category: {e}")
        return jsonify({'error': str(e)}), 500

@category_bp.route('/categories', methods=['GET'])
@jwt_required()
def get_categories():
    """Get all categories for the logged-in user"""
    try:
        user_id = get_jwt_identity()
        mongo = current_app.mongo
        
        categories = Category.get_user_categories(mongo, user_id)
        
        return jsonify({'categories': categories}), 200
        
    except Exception as e:
        print(f"Error fetching categories: {e}")
        return jsonify({'error': str(e)}), 500

@category_bp.route('/categories/<category_id>', methods=['GET'])
@jwt_required()
def get_category(category_id):
    """Get a specific category"""
    try:
        mongo = current_app.mongo
        category = Category.get_category_by_id(mongo, category_id)
        
        if not category:
            return jsonify({'error': 'Category not found'}), 404
        
        return jsonify({'category': category}), 200
        
    except Exception as e:
        print(f"Error fetching category: {e}")
        return jsonify({'error': str(e)}), 500

@category_bp.route('/categories/<category_id>', methods=['PUT'])
@jwt_required()
def update_category(category_id):
    """Update category name"""
    try:
        data = request.get_json()
        
        if not data or not data.get('name'):
            return jsonify({'error': 'Category name is required'}), 400
        
        mongo = current_app.mongo
        success = Category.update_category(mongo, category_id, data['name'])
        
        if not success:
            return jsonify({'error': 'Category not found'}), 404
        
        return jsonify({'message': 'Category updated successfully'}), 200
        
    except Exception as e:
        print(f"Error updating category: {e}")
        return jsonify({'error': str(e)}), 500

@category_bp.route('/categories/<category_id>', methods=['DELETE'])
@jwt_required()
def delete_category(category_id):
    """Delete a category and all its content"""
    try:
        mongo = current_app.mongo
        success = Category.delete_category(mongo, category_id)
        
        if not success:
            return jsonify({'error': 'Category not found'}), 404
        
        return jsonify({'message': 'Category deleted successfully'}), 200
        
    except Exception as e:
        print(f"Error deleting category: {e}")
        return jsonify({'error': str(e)}), 500