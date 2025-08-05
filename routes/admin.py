# ===== routes/admin.py =====
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from bson.objectid import ObjectId
from datetime import datetime
from werkzeug.security import check_password_hash
from utils.auth import login_required
from utils.helpers import parse_form_date, split_technologies, split_achievements
from models.database import Database

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

def init_admin_routes(db: Database):
    
    @admin_bp.route('/login', methods=['GET', 'POST'])
    def admin_login():
        """Admin login page"""
        if request.method == 'POST':
            username = request.form['username']
            password = request.form['password']
            
            admin_user = db.admin_users.find_one({'username': username})
            
            if admin_user and check_password_hash(admin_user['password'], password):
                session['admin_logged_in'] = True
                session['admin_username'] = username
                flash('Login successful!', 'success')
                return redirect(url_for('admin.admin_dashboard'))
            else:
                flash('Invalid username or password!', 'error')
                
        return render_template('admin_login.html')

    @admin_bp.route('/logout')
    def admin_logout():
        """Admin logout"""
        session.pop('admin_logged_in', None)
        session.pop('admin_username', None)
        flash('You have been logged out successfully!', 'success')
        return redirect(url_for('main.index'))

    @admin_bp.route('/')
    @login_required
    def admin_dashboard():
        """Admin dashboard"""
        return render_template('admin.html')

    # Profile Management
    @admin_bp.route('/profile', methods=['GET', 'POST'])
    @login_required
    def admin_profile():
        """Manage profile information"""
        if request.method == 'POST':
            profile_data = {
                'name': request.form['name'],
                'title': request.form['title'],
                'email': request.form['email'],
                'phone': request.form['phone'],
                'location': request.form['location'],
                'bio': request.form['bio'],
                'linkedin': request.form['linkedin'],
                'github': request.form['github'],
                'website': request.form['website']
            }
            
            db.profile.replace_one({}, profile_data, upsert=True)
            flash('Profile updated successfully!', 'success')
            return redirect(url_for('admin.admin_profile'))
        
        user_profile = db.profile.find_one() or {}
        return render_template('admin_profile.html', profile=user_profile)

    # Project Management
    @admin_bp.route('/projects')
    @login_required
    def admin_projects():
        """Manage projects"""
        user_projects = list(db.projects.find().sort('date', -1))
        return render_template('admin_projects.html', projects=user_projects)

    @admin_bp.route('/projects/add', methods=['GET', 'POST'])
    @login_required
    def add_project():
        """Add new project"""
        if request.method == 'POST':
            project_data = {
                'title': request.form['title'],
                'description': request.form['description'],
                'technologies': split_technologies(request.form['technologies']),
                'github_url': request.form['github_url'],
                'live_url': request.form['live_url'],
                'image_url': request.form['image_url'],
                'date': parse_form_date(request.form['date']),
                'featured': 'featured' in request.form
            }
            
            db.projects.insert_one(project_data)
            flash('Project added successfully!', 'success')
            return redirect(url_for('admin.admin_projects'))
        
        return render_template('add_project.html')

    @admin_bp.route('/projects/edit/<project_id>', methods=['GET', 'POST'])
    @login_required
    def edit_project(project_id):
        """Edit existing project"""
        project = db.projects.find_one({'_id': ObjectId(project_id)})
        
        if request.method == 'POST':
            updated_data = {
                'title': request.form['title'],
                'description': request.form['description'],
                'technologies': split_technologies(request.form['technologies']),
                'github_url': request.form['github_url'],
                'live_url': request.form['live_url'],
                'image_url': request.form['image_url'],
                'date': parse_form_date(request.form['date']),
                'featured': 'featured' in request.form
            }
            
            db.projects.update_one({'_id': ObjectId(project_id)}, {'$set': updated_data})
            flash('Project updated successfully!', 'success')
            return redirect(url_for('admin.admin_projects'))
        
        return render_template('edit_project.html', project=project)

    @admin_bp.route('/projects/delete/<project_id>')
    @login_required
    def delete_project(project_id):
        """Delete project"""
        db.projects.delete_one({'_id': ObjectId(project_id)})
        flash('Project deleted successfully!', 'success')
        return redirect(url_for('admin.admin_projects'))

    # Experience Management
    @admin_bp.route('/experience')
    @login_required
    def admin_experience():
        """Manage work experience"""
        user_experience = list(db.experience.find().sort('start_date', -1))
        return render_template('admin_experience.html', experience=user_experience)

    @admin_bp.route('/experience/add', methods=['GET', 'POST'])
    @login_required
    def add_experience():
        """Add work experience"""
        if request.method == 'POST':
            exp_data = {
                'company': request.form['company'],
                'position': request.form['position'],
                'location': request.form['location'],
                'start_date': parse_form_date(request.form['start_date']),
                'end_date': parse_form_date(request.form['end_date']) if request.form['end_date'] else None,
                'current': 'current' in request.form,
                'description': request.form['description'],
                'achievements': split_achievements(request.form['achievements']) if request.form['achievements'] else []
            }
            
            db.experience.insert_one(exp_data)
            flash('Experience added successfully!', 'success')
            return redirect(url_for('admin.admin_experience'))
        
        return render_template('add_experience.html')

    # Skills Management
    @admin_bp.route('/skills')
    @login_required
    def admin_skills():
        """Manage skills"""
        user_skills = list(db.skills.find())
        return render_template('admin_skills.html', skills=user_skills)

    @admin_bp.route('/skills/add', methods=['GET', 'POST'])
    @login_required
    def add_skill():
        """Add skill"""
        if request.method == 'POST':
            skill_data = {
                'name': request.form['name'],
                'category': request.form['category'],
                'proficiency': int(request.form['proficiency'])
            }
            
            db.skills.insert_one(skill_data)
            flash('Skill added successfully!', 'success')
            return redirect(url_for('admin.admin_skills'))
        
        return render_template('add_skill.html')

    @admin_bp.route('/skills/delete/<skill_id>')
    @login_required
    def delete_skill(skill_id):
        """Delete skill"""
        db.skills.delete_one({'_id': ObjectId(skill_id)})
        flash('Skill deleted successfully!', 'success')
        return redirect(url_for('admin.admin_skills'))

    # Messages Management
    @admin_bp.route('/messages')
    @login_required
    def admin_messages():
        """View contact messages"""
        contact_messages = list(db.messages.find().sort('date', -1))
        return render_template('admin_messages.html', messages=contact_messages)

    @admin_bp.route('/messages/mark-read/<message_id>')
    @login_required
    def mark_message_read(message_id):
        """Mark message as read"""
        db.messages.update_one({'_id': ObjectId(message_id)}, {'$set': {'read': True}})
        flash('Message marked as read!', 'success')
        return redirect(url_for('admin.admin_messages'))

    @admin_bp.route('/messages/delete/<message_id>')
    @login_required
    def delete_message(message_id):
        """Delete message"""
        db.messages.delete_one({'_id': ObjectId(message_id)})
        flash('Message deleted successfully!', 'success')
        return redirect(url_for('admin.admin_messages'))

    return admin_bp