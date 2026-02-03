"""
RAG Assistant Web App with Login & About Us - Root Entry Point
Runs from project root to properly serve templates and static files
"""
from flask import Flask, render_template, request, jsonify, redirect, url_for
from flask_cors import CORS
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
import os
import sys

# Add src folder to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Initialize Flask App from ROOT directory
app = Flask(__name__)
app.template_folder = os.path.join(os.path.dirname(__file__), 'templates')
app.static_folder = os.path.join(os.path.dirname(__file__), 'static')
app.static_url_path = '/static'

# Configuration
app.config['SECRET_KEY'] = 'your-secret-key-change-this-in-production'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB max upload

# Enable CORS
CORS(app)

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Import database for users
from database import db

# User class for Flask-Login
class User(UserMixin):
    def __init__(self, user_id, username):
        self.id = str(user_id)  # Store as string for session
        self.username = username
    
    @staticmethod
    def get(user_id):
        try:
            user_id_int = int(user_id)
        except (ValueError, TypeError):
            return None
        user_data = db.get_user_by_id(user_id_int)
        if user_data:
            return User(user_data['id'], user_data['username'])
        return None

@login_manager.user_loader
def load_user(user_id):
    return User.get(user_id)

# ============================================================================
# ROUTES
# ============================================================================

@app.route('/')
def index():
    try:
        if current_user.is_authenticated:
            return render_template('index.html')
    except:
        pass
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    try:
        if current_user.is_authenticated:
            return redirect(url_for('index'))
    except:
        pass
    
    if request.method == 'POST':
        # Handle both JSON and form data
        if request.is_json:
            data = request.get_json()
            username = data.get('username')
            password = data.get('password')
        else:
            username = request.form.get('username')
            password = request.form.get('password')
        
        if not username or not password:
            if request.is_json:
                return jsonify({'success': False, 'message': 'Username and password required'}), 400
            else:
                return render_template('login.html', error='Username and password required')
        
        # Verify user credentials
        if db.verify_password(username, password):
            user_data = db.get_user_by_username(username)
            user = User(user_data['id'], user_data['username'])
            login_user(user, remember=True)
            db.update_last_login(user_data['id'])
            
            if request.is_json:
                return jsonify({'success': True, 'message': 'Login successful', 'redirect': '/'})
            else:
                return redirect(url_for('index'))
        else:
            if request.is_json:
                return jsonify({'success': False, 'message': 'Invalid username or password'}), 401
            else:
                return render_template('login.html', error='Invalid username or password')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        confirm_password = data.get('confirm_password')
        
        # Validation
        if not all([username, email, password, confirm_password]):
            return jsonify({'success': False, 'message': 'All fields required'}), 400
        
        if password != confirm_password:
            return jsonify({'success': False, 'message': 'Passwords do not match'}), 400
        
        if len(password) < 6:
            return jsonify({'success': False, 'message': 'Password must be at least 6 characters'}), 400
        
        # Check if user already exists
        if db.get_user_by_username(username):
            return jsonify({'success': False, 'message': 'Username already exists'}), 400
        
        # Create user
        try:
            user_id = db.create_user(username, email, password)
            user = User(user_id, username)
            login_user(user, remember=True)
            return jsonify({'success': True, 'message': 'Account created successfully', 'redirect': '/'})
        except Exception as e:
            return jsonify({'success': False, 'message': f'Error creating account: {str(e)}'}), 500
    
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/api/health')
def health():
    return jsonify({'status': 'healthy', 'service': 'RAG Assistant API'})

@app.route('/api/info')
@login_required
def api_info():
    return jsonify({
        'user': current_user.username,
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
