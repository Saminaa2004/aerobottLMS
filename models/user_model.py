# models/user_model.py
from werkzeug.security import generate_password_hash, check_password_hash

class User:
    def __init__(self, email, password_hash=None):
        self.email = email
        self.password_hash = password_hash
    
    def set_password(self, password):
        """Hash and set the password"""
        self.password_hash = generate_password_hash(password)
    
    @staticmethod
    def check_password(stored_hash, password):
        """Verify password against stored hash"""
        return check_password_hash(stored_hash, password)
    
    def to_dict(self):
        """Convert user object to dictionary"""
        return {
            'email': self.email,
            'password_hash': self.password_hash
        }
    
    @staticmethod
    def find_by_email(mongo, email):
        """Find user by email in MongoDB"""
        return mongo.db.users.find_one({'email': email})
    
    @staticmethod
    def create_user(mongo, email, password):
        """Create a new user in MongoDB"""
        user = User(email)
        user.set_password(password)
        result = mongo.db.users.insert_one(user.to_dict())
        return result.inserted_id
    
    @staticmethod
    def user_exists(mongo, email):
        """Check if user exists"""
        return mongo.db.users.find_one({'email': email}) is not None


def init_db(mongo):
    """Initialize database with default user"""
    try:
        default_email = 'aerobott22@gmail.com'
        default_password = 'Aerobott@2026!'
        
        # Check if default user exists
        if not User.user_exists(mongo, default_email):
            User.create_user(mongo, default_email, default_password)
            print("✓ Default user created successfully!")
        else:
            print("✓ Default user already exists!")
    except Exception as e:
        print(f"✗ Database initialization error: {e}")