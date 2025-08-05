# ===== routes/main.py =====
from flask import Blueprint, render_template
from models.database import Database

main_bp = Blueprint('main', __name__)

def init_main_routes(db: Database):
    @main_bp.route('/')
    def index():
        """Main portfolio page"""
        user_profile = db.profile.find_one() or {}
        user_projects = list(db.projects.find().sort('date', -1))
        user_skills = list(db.skills.find())
        user_experience = list(db.experience.find().sort('start_date', -1))
        
        return render_template('index.html', 
                             profile=user_profile,
                             projects=user_projects,
                             skills=user_skills,
                             experience=user_experience)

    @main_bp.route('/resume')
    def resume():
        """Resume page"""
        user_profile = db.profile.find_one() or {}
        return render_template('resume.html', profile=user_profile)
    
    return main_bp
