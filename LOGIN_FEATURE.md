# Login System Implementation

## Overview
The RAG Assistant now includes a complete user authentication system with login, registration, and session management.

## Features

### 1. **User Registration**
- Create new user accounts with username, email, and password
- Password requirements enforced (minimum 6 characters)
- Username and email uniqueness validation
- Secure password hashing using werkzeug

### 2. **User Login**
- Login with username and password
- Session management with Flask-Login
- Automatic redirect to login page for unauthenticated users
- Remember last login timestamp

### 3. **Session Management**
- Persistent user sessions
- Automatic logout capability
- User information display in header (username)
- Protected API endpoints require authentication

### 4. **Database Integration**
- SQLite database with users table
- Password hashing with salt
- Last login tracking

## Files Modified

### Backend Files
- **`src/app_web.py`** - Added login/register routes and Flask-Login integration
- **`src/database.py`** - Added user management methods
- **`requirements.txt`** - Added flask-login dependency

### Frontend Files
- **`templates/login.html`** - New login page with form and styling
- **`templates/register.html`** - New registration page with form and styling
- **`templates/index.html`** - Updated header with user info and logout button
- **`static/css/style.css`** - Added styles for header controls and user info

## Installation

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

This will install `flask-login==0.6.2` along with all other dependencies.

### 2. Database Initialization
The user table is automatically created when the application starts for the first time.

## Usage

### Running the Application
```bash
cd src
python app_web.py
```

The application will start and automatically create the users table if it doesn't exist.

### First Access
1. Navigate to `http://localhost:5000/`
2. You will be redirected to `/login` page
3. Click "Sign up here" to create a new account
4. Fill in username, email, and password
5. Click "Create Account"
6. You will be automatically logged in and redirected to the main dashboard

### Subsequent Access
1. Go to `http://localhost:5000/`
2. Enter your username and password
3. Click "Sign In"
4. You will be redirected to the dashboard

### Logout
- Click the "Logout" button in the top-right corner of the dashboard

## Security Considerations

### Production Deployment
⚠️ **IMPORTANT**: Before deploying to production:

1. **Change Secret Key** - Update `app.config['SECRET_KEY']` in `src/app_web.py` to a strong random string:
   ```python
   app.config['SECRET_KEY'] = 'your-strong-random-secret-key-here'
   ```

2. **Enable HTTPS** - Use HTTPS in production to protect passwords in transit

3. **Password Hashing** - Passwords are already hashed using werkzeug's security functions

4. **Database Backups** - Regularly backup your SQLite database file

5. **Rate Limiting** - Consider adding rate limiting to login/register endpoints for production

### Current Security Features
- ✅ Password hashing with salt
- ✅ Session management
- ✅ Login required decorators on API endpoints
- ✅ CSRF protection via session tokens
- ⚠️ TODO: Rate limiting on login attempts
- ⚠️ TODO: Email verification
- ⚠️ TODO: Password recovery mechanism

## API Changes

### Protected Endpoints
The following API endpoints now require authentication:
- `/api/ask` - Ask questions
- `/api/batch-ask` - Batch questions
- `/api/upload` - Upload documents
- `/api/documents` - List documents
- `/api/check-duplicates` - Check for duplicates
- `/api/feedback` - Submit feedback
- And all other API endpoints (except `/api/health`)

### Authentication Method
Include session cookies in requests (handled automatically by browser). For API calls from other applications, implement OAuth2 or token-based authentication.

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP
)
```

## Troubleshooting

### Issue: "Unable to locate a Flask application" error
**Solution**: Make sure you're running the app from the `src/` directory:
```bash
cd src
python app_web.py
```

### Issue: Login page appears but login fails
**Solution**: Clear browser cookies and try again. Check that the database file exists at `data/rag_assistant.db`.

### Issue: "404 Not Found" on login/register pages
**Solution**: Ensure template files exist at:
- `templates/login.html`
- `templates/register.html`

### Issue: Password hashing errors
**Solution**: Ensure werkzeug is properly installed:
```bash
pip install werkzeug==3.0.0
```

## Future Enhancements

1. **Email Verification** - Send confirmation email on registration
2. **Password Recovery** - Implement forgot password functionality
3. **Two-Factor Authentication** - Add 2FA for enhanced security
4. **OAuth Integration** - Support Google/GitHub login
5. **User Profiles** - User profile pages with settings
6. **Rate Limiting** - Prevent brute force attacks
7. **Activity Logging** - Track user activities
8. **Admin Panel** - User management interface

## Support
For issues or questions about the login system, please check the main README.md or contact support.
