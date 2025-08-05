from flask import Blueprint, request, jsonify
from datetime import datetime
from utils.auth import login_required
from models.database import Database

api_bp = Blueprint('api', __name__, url_prefix='/api')

def init_api_routes(db: Database):
    
    @api_bp.route('/contact', methods=['POST'])
    def contact():
        """Handle contact form submission"""
        try:
            # Get form data - check both form and JSON
            if request.is_json:
                data = request.get_json()
                name = data.get('name')
                email = data.get('email')
                message = data.get('message')
            else:
                name = request.form.get('name')
                email = request.form.get('email')
                message = request.form.get('message')
            
            # Validate required fields
            if not name or not email or not message:
                return jsonify({'status': 'error', 'message': 'All fields are required!'})
            
            # Save to database
            contact_data = {
                'name': name,
                'email': email,
                'message': message,
                'date': datetime.now(),
                'read': False
            }
            
            db.messages.insert_one(contact_data)
            return jsonify({'status': 'success', 'message': 'Message sent successfully!'})
            
        except Exception as e:
            print(f"Contact form error: {e}")
            return jsonify({'status': 'error', 'message': 'Failed to send message. Please try again.'})

    return api_bp
