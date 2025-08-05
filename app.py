# ===== app.py =====
from flask import Flask
from config import Config
from models.database import Database
from routes.main import init_main_routes
from routes.admin import init_admin_routes
from routes.api import init_api_routes

def create_app(config_class=Config):
    """Application factory pattern"""
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize database
    db = Database(app.config['MONGODB_URI'], app.config['DATABASE_NAME'])
    
    # Initialize admin user
    db.init_admin_user(app.config['ADMIN_USERNAME'], app.config['ADMIN_PASSWORD'])
    
    # Register blueprints
    app.register_blueprint(init_main_routes(db))
    app.register_blueprint(init_admin_routes(db))
    app.register_blueprint(init_api_routes(db))
    
    # Store database instance for cleanup
    app.db = db
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)