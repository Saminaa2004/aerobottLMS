from datetime import datetime
from bson import ObjectId

class Category:
    @staticmethod
    def create_category(mongo, name, user_id):
        """Create a new category"""
        categories_collection = mongo.db.categories
        
        category_data = {
            'name': name,
            'user_id': ObjectId(user_id),
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        }
        
        result = categories_collection.insert_one(category_data)
        category_data['_id'] = result.inserted_id
        return category_data
    
    @staticmethod
    def get_user_categories(mongo, user_id):
        """Get all categories for a user"""
        categories = list(mongo.db.categories.find({
            'user_id': ObjectId(user_id)
        }).sort('created_at', -1))
        
        # Convert ObjectId to string for JSON serialization
        for category in categories:
            category['_id'] = str(category['_id'])
            category['user_id'] = str(category['user_id'])
        
        return categories
    
    @staticmethod
    def get_category_by_id(mongo, category_id):
        """Get a category by ID"""
        category = mongo.db.categories.find_one({'_id': ObjectId(category_id)})
        if category:
            category['_id'] = str(category['_id'])
            category['user_id'] = str(category['user_id'])
        return category
    
    @staticmethod
    def update_category(mongo, category_id, name):
        """Update category name"""
        result = mongo.db.categories.update_one(
            {'_id': ObjectId(category_id)},
            {'$set': {'name': name, 'updated_at': datetime.utcnow()}}
        )
        return result.modified_count > 0
    
    @staticmethod
    def delete_category(mongo, category_id):
        """Delete a category and all its content"""
        # Delete all content associated with this category
        mongo.db.content.delete_many({'category_id': ObjectId(category_id)})
        
        # Delete the category
        result = mongo.db.categories.delete_one({'_id': ObjectId(category_id)})
        return result.deleted_count > 0