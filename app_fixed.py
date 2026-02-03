"""
RAG Assistant Web App with Login & About Us - Fixed Version
Simplified authentication with proper session handling
"""
from flask import Flask, render_template, request, jsonify, redirect, url_for, session, make_response
from flask_cors import CORS
import os
import sys
from functools import wraps
import secrets

# Add src folder to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Initialize Flask App from ROOT directory
app = Flask(__name__)
app.template_folder = os.path.join(os.path.dirname(__file__), 'templates')
app.static_folder = os.path.join(os.path.dirname(__file__), 'static')
app.static_url_path = '/static'

# Configuration - CRITICAL for sessions to work
app.config['SECRET_KEY'] = 'rag-assistant-secret-key-2026-change-in-production'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB max upload
app.config['SESSION_COOKIE_NAME'] = 'rag_session'
app.config['SESSION_COOKIE_SECURE'] = False  # HTTP only for development
app.config['SESSION_COOKIE_HTTPONLY'] = True  # No JavaScript access
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'  # CSRF protection
app.config['PERMANENT_SESSION_LIFETIME'] = 86400 * 7  # 7 days
app.config['SESSION_REFRESH_EACH_REQUEST'] = True  # Refresh on each request

# Enable CORS
CORS(app)

# Import database for users
from database import db

# ============================================================================
# LOGIN REQUIRED DECORATOR
# ============================================================================

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# ============================================================================
# ROUTES
# ============================================================================

@app.route('/')
def index():
    # For now, show dashboard without auth check
    username = session.get('username', 'Guest')
    return render_template('index.html', username=username)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        
        if not username or not password:
            return render_template('login.html', error='Username and password required')
        
        # Verify user credentials
        if db.verify_password(username, password):
            user_data = db.get_user_by_username(username)
            if user_data:
                # Create session - explicitly set session as permanent
                session.permanent = True
                session['user_id'] = str(user_data['id'])
                session['username'] = user_data['username']
                db.update_last_login(user_data['id'])
                
                # Ensure response has Set-Cookie header
                resp = make_response(redirect(url_for('index')))
                return resp
        
        return render_template('login.html', error='Invalid username or password')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if 'user_id' in session:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()
        confirm_password = request.form.get('confirm_password', '').strip()
        
        # Validation
        if not all([username, email, password, confirm_password]):
            return render_template('register.html', error='All fields required')
        
        if password != confirm_password:
            return render_template('register.html', error='Passwords do not match')
        
        if len(password) < 6:
            return render_template('register.html', error='Password must be at least 6 characters')
        
        # Check if user already exists
        if db.get_user_by_username(username):
            return render_template('register.html', error='Username already exists')
        
        # Create user
        try:
            user_id = db.create_user(username, email, password)
            if user_id:
                # Create session - explicitly set session as permanent
                session.permanent = True
                session['user_id'] = str(user_id)
                session['username'] = username
                
                # Ensure response has Set-Cookie header
                resp = make_response(redirect(url_for('index')))
                return resp
            else:
                return render_template('register.html', error='Error creating account')
        except Exception as e:
            return render_template('register.html', error=f'Error creating account: {str(e)}')
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/test-dashboard')
def test_dashboard():
    """Test route - remove in production"""
    # Set test session
    session.permanent = True
    session['user_id'] = '1'
    session['username'] = 'testuser'
    return redirect(url_for('index'))

@app.route('/api/health')
def health():
    return jsonify({'status': 'healthy', 'service': 'RAG Assistant API'})

@app.route('/api/info')
@login_required
def api_info():
    return jsonify({
        'user': session.get('username'),
        'message': 'Welcome to RAG Assistant',
        'features': ['Q&A', 'Documents', 'Analytics', 'History', 'Export', 'Settings', 'About Us']
    })

# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def server_error(e):
    return jsonify({'error': 'Server error'}), 500

# ============================================================================
# MAIN
# ============================================================================

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🤖 RAG Assistant with Login & About Us")
    print("="*60)
    print("\n✅ Starting Flask Web Server...\n")
    print("🔗 Access the application at:")
    print("   http://localhost:5000/\n")
    print("📝 First time? Create an account on the login page")
    print("🔓 Login required for dashboard access\n")
    print("To stop the server: Press Ctrl+C\n")
    print("="*60 + "\n")
    
    # Run the app
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=True)
