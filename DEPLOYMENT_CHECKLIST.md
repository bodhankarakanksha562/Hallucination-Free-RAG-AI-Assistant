# 📋 Deployment & Setup Checklist

## Pre-Launch Checklist

### Dependencies
- [x] Updated `requirements.txt` with new packages
- [x] werkzeug 3.0.0 (file upload)
- [x] pypdf 3.16.0 (PDF support)
- [x] reportlab 4.0.4 (PDF generation)
- [x] python-docx 0.8.11 (DOCX support)

### Installation
```bash
# Run this command
pip install -r requirements.txt
```

### Environment Setup
- [ ] Create `.env` file
- [ ] Add OPENAI_API_KEY
- [ ] (Optional) Add ANTHROPIC_API_KEY for Anthropic support
- [ ] Set other configs if needed

```bash
# Example .env
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-... (optional)
LLM_MODEL=gpt-3.5-turbo
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Directories
- [x] `data/` directory exists
- [x] `data/chroma_db/` will auto-create
- [x] `data/uploads/` will auto-create
- [x] `data/rag_assistant.db` will auto-create

---

## Files Summary

### New Python Modules (4)
```
src/database.py               ← Chat history, feedback, analytics
src/advanced_retrieval.py     ← Filtering, expansion, reranking
src/ai_services.py            ← Verification, summarization, graphs
src/analytics.py              ← Export, reporting, metrics
```

### Modified Python Files (2)
```
src/config.py                 ← New settings & feature flags
src/app_web.py                ← New endpoints & integrations
```

### Frontend Updates (3)
```
templates/index.html          ← 6-tab interface
static/js/app.js              ← 800+ line feature implementation
static/css/style.css          ← Dark mode + responsive design
```

### Documentation (4)
```
FEATURES_IMPLEMENTATION.md     ← Complete feature guide
QUICK_START_20_FEATURES.md    ← User guide with examples
IMPLEMENTATION_COMPLETE.md    ← This implementation summary
DEPLOYMENT_CHECKLIST.md       ← This file
```

---

## Server Startup

### Step 1: Navigate to Project
```bash
cd c:\Users\akank\OneDrive\Desktop\rag_project
```

### Step 2: Install Dependencies (First Time Only)
```bash
pip install -r requirements.txt
```

### Step 3: Start Server
```bash
python src/app_web.py
```

### Step 4: Access Interface
```
http://localhost:5000
```

---

## Verification Steps

### 1. Check Server is Running
```bash
# Should see startup message with all features
curl http://localhost:5000/api/health
# Response: {"status": "healthy", ...}
```

### 2. Test Basic Q&A
- Go to http://localhost:5000
- Type "What is AI?" in Q&A tab
- Should get mock response (without OpenAI key)

### 3. Test Document Upload
- Go to Documents tab
- Try uploading a text file
- Should appear in document list

### 4. Test Analytics
- Go to Analytics tab
- Click "Refresh" on Performance Metrics
- Should show initialized values

### 5. Test Dark Mode
- Click 🌙 button in header
- Interface should toggle to dark theme

### 6. Test Export
- Go to History tab
- Click "Export" button
- Choose a format
- File should download

---

## Database Setup

### Auto-Initialization
- Database creates on first run
- All 5 tables auto-created
- No manual setup needed

### Database Location
```
./data/rag_assistant.db
```

### Tables Created
1. `chat_history` - Conversations
2. `feedback` - User ratings
3. `documents` - Document metadata
4. `query_analytics` - Query tracking
5. `conversation_summaries` - Summary storage

### To Reset Database
```bash
# Delete the database file
del data\rag_assistant.db

# Restart server - it will recreate fresh
python src/app_web.py
```

---

## Vector Database Setup

### Chroma DB
- Auto-initializes at: `./data/chroma_db/`
- Persisted across restarts
- Vector embeddings stored
- Optimized for semantic search

### To Reset Embeddings
```bash
# Remove chroma directory
rmdir /s data\chroma_db

# Restart server - will recreate
python src/app_web.py

# Re-upload documents if needed
```

---

## Configuration Guide

### Feature Flags (`src/config.py`)
```python
enable_chat_history = True      # Store conversations
enable_feedback = True           # Collect user ratings
enable_analytics = True          # Track metrics
enable_verification = True       # Verify answers
enable_query_expansion = True    # Expand queries
enable_reranking = True          # Rerank results
enable_chunking = True           # Show text chunks
```

### Performance Settings
```python
top_k_retrieval = 5              # Documents per query
chunk_size = 500                 # Tokens per chunk
chunk_overlap = 50               # Overlap between chunks
confidence_threshold = 0.6       # Min confidence for answers
```

### Upload Settings
```python
max_upload_size_mb = 50          # Max file size
supported_formats = ["txt", "pdf", "docx"]
```

### LLM Settings
```python
llm_temperature = 0.2            # Lower = consistent
llm_max_tokens = 1000            # Max response length
```

---

## Production Checklist

- [ ] `.env` file created with API key
- [ ] All dependencies installed
- [ ] Database initialized (first run)
- [ ] Server starts without errors
- [ ] Web UI loads at localhost:5000
- [ ] Q&A works (with OpenAI key)
- [ ] Document upload works
- [ ] Analytics display
- [ ] Dark mode toggles
- [ ] Export works
- [ ] No console errors

---

## Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'database'"
**Solution**: Make sure in `src/` directory when running:
```bash
cd c:\Users\akank\OneDrive\Desktop\rag_project
python src/app_web.py
```

### Issue: "OPENAI_API_KEY not set"
**Solution**: Set environment variable in `.env`:
```
OPENAI_API_KEY=your-actual-key
```

### Issue: "Database is locked"
**Solution**: Ensure only one server instance running
```bash
# Kill any existing processes
taskkill /IM python.exe /F
# Then restart
python src/app_web.py
```

### Issue: "Port 5000 already in use"
**Solution**: Either close other app or use different port:
```python
# In app_web.py, change:
app.run(port=5001)  # Instead of 5000
```

### Issue: "Upload fails with large files"
**Solution**: Increase limit in `config.py`:
```python
max_upload_size_mb = 100  # Increase from 50
```

---

## Performance Tuning

### For Faster Responses
```python
# Fewer documents retrieved
top_k_retrieval = 3

# Disable expensive features
enable_query_expansion = False
enable_reranking = False
enable_verification = False
```

### For Better Quality
```python
# More documents
top_k_retrieval = 10

# Higher confidence threshold
confidence_threshold = 0.7

# All features enabled
enable_query_expansion = True
enable_reranking = True
enable_verification = True
```

### For Cost Optimization (OpenAI)
```python
# Fewer calls
llm_max_tokens = 500

# Cheaper model
llm_model = "gpt-3.5-turbo"

# Don't verify every answer
enable_verification = False
```

---

## Monitoring

### Check Server Health
```bash
curl http://localhost:5000/api/health
```

### Monitor Performance
- Go to Analytics tab
- Check Performance Metrics
- Monitor success rate and response times

### Database Size
```bash
# Check database file size
dir .\data\rag_assistant.db
```

### Log Files
- Server logs print to console
- Check for errors/warnings
- Stack traces shown for debugging

---

## Backup & Recovery

### Backup Data
```bash
# Backup database
copy data\rag_assistant.db data\rag_assistant.db.backup

# Backup uploads
xcopy data\uploads\ data\uploads_backup\ /E /I

# Backup vector DB
xcopy data\chroma_db\ data\chroma_db_backup\ /E /I
```

### Restore Data
```bash
# Restore database
copy data\rag_assistant.db.backup data\rag_assistant.db

# Restore uploads
xcopy data\uploads_backup\ data\uploads\ /E /I /Y
```

---

## API Testing

### Health Check
```bash
curl http://localhost:5000/api/health
```

### List Documents
```bash
curl http://localhost:5000/api/documents
```

### Get Analytics
```bash
curl http://localhost:5000/api/analytics/performance
```

### Upload File
```bash
curl -F "file=@test.txt" http://localhost:5000/api/upload
```

---

## Updating Features

### Add New Document Type
1. Update `config.py`:
```python
supported_formats = ["txt", "pdf", "docx", "md"]
```

2. Restart server

### Change Confidence Threshold
1. Update `config.py`:
```python
confidence_threshold = 0.7
```

2. Affects new queries only

### Enable/Disable Features
1. Toggle in `config.py`
2. Changes take effect on restart

---

## Support & Documentation

### Available Documentation
- `FEATURES_IMPLEMENTATION.md` - Detailed feature guide
- `QUICK_START_20_FEATURES.md` - User guide
- `IMPLEMENTATION_COMPLETE.md` - Implementation overview
- This file - Deployment guide

### API Documentation
- All endpoints documented in `app_web.py`
- Request/response formats shown
- Error codes documented

### Inline Code Comments
- Feature implementations commented
- Database operations documented
- Algorithm explanations included

---

## Version Info

- **Version**: 1.0.0 - Advanced Features
- **Release Date**: January 20, 2026
- **Python Version**: 3.8+
- **Status**: Production Ready ✅

---

## Next Steps After Deployment

1. **Test All Features** - Verify each advanced feature works
2. **Upload Documents** - Build knowledge base
3. **Monitor Analytics** - Check system performance
4. **Collect Feedback** - Improve answers
5. **Export Results** - Share findings with team

---

## Support Contacts

For issues:
1. Check documentation in repo
2. Review log output
3. Verify `.env` configuration
4. Check database integrity
5. Review feature flags in config

---

## ✅ Ready to Launch!

Once you've completed this checklist, your RAG Assistant with advanced features is ready for production use.

Start by running:
```bash
python src/app_web.py
```

Then visit: http://localhost:5000

Enjoy! 🚀
