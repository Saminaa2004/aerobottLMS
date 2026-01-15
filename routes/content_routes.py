# routes/content_routes.py
from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.content_model import Content
from models.category_model import Category

content_bp = Blueprint('content', __name__)

@content_bp.route('/categories/<category_id>/content', methods=['POST'])
@jwt_required()
def create_content(category_id):
    """Create new content in a category"""
    try:
        data = request.get_json()
        
        if not data or not data.get('title') or not data.get('type') or not data.get('url'):
            return jsonify({'error': 'Title, type, and url are required'}), 400
        
        # Validate content type
        valid_types = ['video', 'image', 'ppt', 'pdf', 'document']
        if data['type'] not in valid_types:
            return jsonify({'error': f'Type must be one of: {", ".join(valid_types)}'}), 400
        
        mongo = current_app.mongo
        
        # Verify category exists
        category = Category.get_category_by_id(mongo, category_id)
        if not category:
            return jsonify({'error': 'Category not found'}), 404
        
        content = Content.create_content(
            mongo,
            category_id,
            data['title'],
            data['type'],
            data['url'],
            data.get('description', '')
        )
        
        return jsonify({
            'message': 'Content created successfully',
            'content': {
                '_id': str(content['_id']),
                'title': content['title'],
                'type': content['type'],
                'url': content['url'],
                'description': content['description']
            }
        }), 201
        
    except Exception as e:
        print(f"Error creating content: {e}")
        return jsonify({'error': str(e)}), 500

@content_bp.route('/categories/<category_id>/content', methods=['GET'])
@jwt_required()
def get_category_content(category_id):
    """Get all content for a category"""
    try:
        mongo = current_app.mongo
        
        # Verify category exists
        category = Category.get_category_by_id(mongo, category_id)
        if not category:
            return jsonify({'error': 'Category not found'}), 404
        
        content = Content.get_category_content(mongo, category_id)
        
        return jsonify({'content': content}), 200
        
    except Exception as e:
        print(f"Error fetching content: {e}")
        return jsonify({'error': str(e)}), 500

@content_bp.route('/content/<content_id>', methods=['GET'])
@jwt_required()
def get_content(content_id):
    """Get specific content by ID"""
    try:
        mongo = current_app.mongo
        content = Content.get_content_by_id(mongo, content_id)
        
        if not content:
            return jsonify({'error': 'Content not found'}), 404
        
        return jsonify({'content': content}), 200
        
    except Exception as e:
        print(f"Error getting content: {e}")
        return jsonify({'error': str(e)}), 500

@content_bp.route('/content/<content_id>', methods=['PUT'])
@jwt_required()
def update_content(content_id):
    """Update content details"""
    try:
        data = request.get_json()
        
        mongo = current_app.mongo
        success = Content.update_content(
            mongo,
            content_id,
            data.get('title'),
            data.get('url'),
            data.get('description')
        )
        
        if not success:
            return jsonify({'error': 'Content not found'}), 404
        
        return jsonify({'message': 'Content updated successfully'}), 200
        
    except Exception as e:
        print(f"Error updating content: {e}")
        return jsonify({'error': str(e)}), 500

@content_bp.route('/content/<content_id>', methods=['DELETE'])
@jwt_required()
def delete_content(content_id):
    """Delete content"""
    try:
        mongo = current_app.mongo
        success = Content.delete_content(mongo, content_id)
        
        if not success:
            return jsonify({'error': 'Content not found'}), 404
        
        return jsonify({'message': 'Content deleted successfully'}), 200
        
    except Exception as e:
        print(f"Error deleting content: {e}")
        return jsonify({'error': str(e)}), 500