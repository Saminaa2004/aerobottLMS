from datetime import datetime
from bson import ObjectId

class Content:
    @staticmethod
    def create_content(mongo, category_id, title, content_type, url, description=''):
        """Create new content (video, image, ppt, or pdf)"""
        content_collection = mongo.db.content
        
        content_data = {
            'category_id': ObjectId(category_id),
            'title': title,
            'type': content_type,  # 'video', 'image', 'ppt', 'pdf'
            'url': url,
            'description': description,
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        }
        
        result = content_collection.insert_one(content_data)
        content_data['_id'] = result.inserted_id
        return content_data
    
    @staticmethod
    def get_category_content(mongo, category_id):
        """Get all content for a category"""
        content_list = list(mongo.db.content.find({
            'category_id': ObjectId(category_id)
        }).sort('created_at', -1))
        
        # Convert ObjectId to string
        for content in content_list:
            content['_id'] = str(content['_id'])
            content['category_id'] = str(content['category_id'])
        
        return content_list
    
    @staticmethod
    def get_content_by_id(mongo, content_id):
        """Get specific content by ID"""
        content = mongo.db.content.find_one({'_id': ObjectId(content_id)})
        if content:
            content['_id'] = str(content['_id'])
            content['category_id'] = str(content['category_id'])
        return content
    
    @staticmethod
    def update_content(mongo, content_id, title=None, url=None, description=None):
        """Update content details"""
        update_data = {'updated_at': datetime.utcnow()}
        
        if title:
            update_data['title'] = title
        if url:
            update_data['url'] = url
        if description is not None:
            update_data['description'] = description
        
        result = mongo.db.content.update_one(
            {'_id': ObjectId(content_id)},
            {'$set': update_data}
        )
        return result.modified_count > 0
    
    @staticmethod
    def delete_content(mongo, content_id):
        """Delete content"""
        result = mongo.db.content.delete_one({'_id': ObjectId(content_id)})
        return result.deleted_count > 0