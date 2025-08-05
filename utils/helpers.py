# ===== utils/helpers.py =====
from datetime import datetime

def format_date_for_form(date_obj):
    """Format datetime object for HTML date input"""
    if date_obj:
        return date_obj.strftime('%Y-%m-%d')
    return ''

def parse_form_date(date_string):
    """Parse date string from form"""
    if date_string:
        return datetime.strptime(date_string, '%Y-%m-%d')
    return None

def split_technologies(tech_string):
    """Split comma-separated technologies string"""
    return [tech.strip() for tech in tech_string.split(',') if tech.strip()]

def split_achievements(achievements_string):
    """Split newline-separated achievements"""
    return [achievement.strip() for achievement in achievements_string.split('\n') if achievement.strip()]
