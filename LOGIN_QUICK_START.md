# Quick Start: Login System

## 30-Second Setup

### 1. Install Dependencies
```bash
pip install flask-login==0.6.2
```

### 2. Run the Application
```bash
cd src
python app_web.py
```

### 3. Create Account
- Go to `http://localhost:5000/`
- Click "Sign up here"
- Fill in username, email, password
- Click "Create Account"

### 4. You're In!
After registration, you'll be logged in automatically and can start using the assistant.

---

## Login Tests

### Test User Account
You can create test accounts with any username/email combination. Example:
- **Username**: demo
- **Email**: demo@example.com
- **Password**: demo123456

### What's Protected
Once logged in, you can access:
- ✅ Ask questions (Q&A tab)
- ✅ Upload documents
- ✅ View document list
- ✅ See analytics
- ✅ Export data
- ✅ All other features

### What's Not Protected
- ❌ Health check endpoint (`/api/health`)
- ❌ Login/Register pages (redirects if already logged in)

---

## Features at a Glance

| Feature | Status | Details |
|---------|--------|---------|
| User Registration | ✅ Complete | Create new accounts with email validation |
| User Login | ✅ Complete | Secure login with password hashing |
| Session Management | ✅ Complete | Automatic session handling |
| Protected APIs | ✅ Complete | 18+ endpoints require authentication |
| User Display | ✅ Complete | Shows username in header |
| Logout | ✅ Complete | One-click logout from dashboard |

---

## Keyboard Shortcuts

- **Enter** on login/register forms - Submit
- Click **Logout** button - Sign out

---

## Database Location
SQLite database with user accounts is stored at:
```
data/rag_assistant.db
```

Users table contains:
- username (unique)
- email (unique)
- password_hash (bcrypt hashed)
- created_at
- last_login

---

## Common Tasks

### Reset User Password
1. Delete the user from database manually, or
2. Create a new account with different username

### View All Users
```python
python -c "
import sqlite3
conn = sqlite3.connect('data/rag_assistant.db')
c = conn.cursor()
c.execute('SELECT id, username, email, created_at FROM users')
for row in c.fetchall():
    print(row)
conn.close()
"
```

### Change Secret Key (Important for Production!)
Edit `src/app_web.py` and change this line:
```python
app.config['SECRET_KEY'] = 'your-super-secret-key-change-in-production'
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Login button doesn't work | Check browser console for errors, ensure JavaScript is enabled |
| Can't register account | Username or email already exists, try different values |
| Password too short | Password must be at least 6 characters |
| Forgot password | Currently no recovery. Create new account or contact admin |
| Session expired | Log back in |

---

## Next Steps

1. ✅ You've got login working!
2. Try uploading some documents
3. Ask questions with the RAG assistant
4. Export your conversation history
5. (Optional) Deploy to production and change the SECRET_KEY

Enjoy your secure RAG Assistant! 🚀
