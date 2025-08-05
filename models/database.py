
# ===== models/database.py =====
from pymongo import MongoClient
from datetime import datetime
from werkzeug.security import generate_password_hash

class Database:
    def __init__(self, uri, db_name):
        self.client = MongoClient(uri)
        self.db = self.client[db_name]
        
        # Collections
        self.projects = self.db.projects
        self.skills = self.db.skills
        self.experience = self.db.experience
        self.profile = self.db.profile
        self.messages = self.db.messages
        self.admin_users = self.db.admin_users
    
    def init_admin_user(self, username, password):
        """Initialize default admin user"""
        self.admin_users.delete_many({})
        
        admin_data = {
            'username': username,
            'password': generate_password_hash(password),
            'created_date': datetime.now()
        }
        self.admin_users.insert_one(admin_data)
        
    def close_connection(self):
        """Close database connection"""
        self.client.close()
