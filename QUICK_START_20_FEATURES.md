# 🚀 Quick Start Guide - Advanced Features

## Installation & Setup

### 1. Install Dependencies
```bash
cd c:\Users\akank\OneDrive\Desktop\rag_project
pip install -r requirements.txt
```

### 2. Set Environment Variables
Create/update `.env` file:
```
OPENAI_API_KEY=your-key-here
ANTHROPIC_API_KEY=your-key-here (optional)
LLM_MODEL=gpt-3.5-turbo
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
CONFIDENCE_THRESHOLD=0.6
MAX_UPLOAD_SIZE_MB=50
```

### 3. Start the Server
```bash
python src/app_web.py
```

Server starts at: **http://localhost:5000**

---

## 📖 Feature Tour

### **Tab 1: Q&A** (Question Answering)
1. **Ask a Question**
   - Type in the input field
   - Or select from autocomplete suggestions
   - Answer displays with confidence score and sources

2. **Advanced Search Options**
   - Toggle "Query Expansion" for broader coverage
   - Toggle "Re-ranking" for better relevance
   - Toggle "Verify Response" for LLM-powered validation

3. **Response Details**
   - Confidence percentage
   - Response time
   - Retrieved documents count
   - Source attribution
   - Retrieved text chunks
   - Verification results

4. **Batch Questions**
   - Enter multiple questions (one per line)
   - Click "Ask All" to process in batch

5. **Feedback**
   - Rate answers as helpful/unhelpful
   - Influences analytics

---

### **Tab 2: Documents** (Document Management)

1. **Upload Documents**
   - Drag-and-drop files into the upload area
   - Or click to browse and select files
   - Add optional author name and version
   - Supports: `.txt`, `.pdf`, `.docx`

2. **View Documents**
   - See all uploaded documents
   - File size, type, and metadata
   - Author and version info

3. **Check for Duplicates**
   - Click "Check for Duplicates"
   - Shows similarity percentages
   - Identifies redundant documents

4. **Document Actions**
   - Load from Folder (scans default directory)
   - Clear All (delete all documents)

---

### **Tab 3: Analytics** (Performance & Insights)

1. **Performance Metrics**
   - Total Queries: How many questions asked
   - Avg Response Time: LLM + Retrieval time
   - Avg Confidence: Average answer reliability
   - Success Rate: % of grounded answers

2. **Top Queries**
   - Most frequently asked questions
   - Confidence scores per query
   - Track user interests

3. **Document Coverage Report**
   - Total documents and chunks in KB
   - Coverage rate (% of questions answered)
   - Recommendations for improvement

4. **Feedback Statistics**
   - Total feedback received
   - Helpful vs unhelpful ratio
   - Average user rating

---

### **Tab 4: History** (Conversation Management)

1. **View Chat History**
   - All questions and answers in session
   - Timestamps and confidence scores
   - Sort by recent first

2. **Summarize Conversation**
   - Auto-generates 2-3 sentence summary
   - Extracts key topics
   - Shows as tags

3. **Clear History**
   - Wipes current session
   - Starts fresh session ID

---

### **Tab 5: Export** (Download Options)

1. **Choose Format**
   - **Markdown** (.md) - Best for documentation
   - **PDF** (.pdf) - Professional formatting
   - **JSON** (.json) - For developers
   - **CSV** (.csv) - For spreadsheets

2. **Download**
   - Click format button
   - File auto-downloads
   - Complete with all metadata

---

### **Tab 6: Settings** (Configuration)

1. **LLM Configuration**
   - Select Provider: OpenAI, Anthropic, or Ollama
   - Choose specific Model
   - Click "Switch Model" to activate

2. **Knowledge Graph**
   - Click "Build Graph"
   - Extracts entities and relationships
   - Shows top entities found

3. **Advanced Options**
   - Enable/Disable Chat History
   - Enable/Disable Analytics
   - Enable/Disable Feedback

---

## 🎨 Dark Mode

Click the **🌙 Dark Mode** button in the header to toggle theme. Your preference is saved automatically.

---

## 💡 Pro Tips

### For Better Answers
1. **Use Query Expansion** for broader search coverage
2. **Enable Verification** for critical information
3. **Review Sources** to validate claims
4. **Check Confidence Score** - Low scores indicate uncertainty

### For Better Analytics
1. **Regularly check Coverage Report** to identify gaps
2. **Upload diverse documents** - Quality of knowledge base matters
3. **Monitor Top Queries** to understand user needs
4. **Review feedback** to improve system performance

### For Document Management
1. **Check for duplicates** before batch uploads
2. **Add metadata** (author, version) for tracking
3. **Organize by type** (docs, research, manuals)
4. **Use clear filenames** - Helps with retrieval

### For Exports
1. **Markdown** for sharing findings
2. **PDF** for formal reports
3. **JSON** for integrations
4. **CSV** for further analysis

---

## 🔌 API Usage Examples

### Ask a Question with All Features
```bash
curl -X POST http://localhost:5000/api/ask \
  -H "Content-Type: application/json" \
  -H "X-Session-ID: your-session-id" \
  -d '{
    "question": "What is machine learning?",
    "use_expansion": true,
    "use_reranking": true,
    "use_verification": true,
    "filters": {
      "sources": ["file1.txt"],
      "types": ["txt", "pdf"],
      "date_range": ["2024-01-01", "2024-12-31"]
    }
  }'
```

### Upload a Document
```bash
curl -X POST http://localhost:5000/api/upload \
  -F "file=@document.pdf" \
  -F "author=John Doe" \
  -F "version=1.0"
```

### Get Performance Metrics
```bash
curl http://localhost:5000/api/analytics/performance
```

### Export Conversation
```bash
curl http://localhost:5000/api/export/session-id-here/pdf \
  -o conversation.pdf
```

### Get Query Suggestions
```bash
curl "http://localhost:5000/api/suggestions?prefix=mach&limit=5"
```

---

## 🐛 Troubleshooting

### **"RAG Assistant not initialized"**
- Check `OPENAI_API_KEY` in `.env`
- Restart server

### **"No documents found"**
- Upload documents in Documents tab
- Or place files in `data/documents/` folder

### **"Low confidence" responses**
- Add more relevant documents
- Check document quality
- Try Query Expansion

### **Slow response times**
- Reduce number of retrieved documents in config
- Disable Verification
- Disable Query Expansion

### **Database errors**
- Delete `data/rag_assistant.db`
- Server will recreate on restart

---

## 📊 Database Location

All data stored in SQLite at:
```
./data/rag_assistant.db
```

Vector embeddings stored in Chroma at:
```
./data/chroma_db/
```

Uploaded files stored at:
```
./data/uploads/
```

---

## 🔄 Common Workflows

### Workflow 1: Building Knowledge Base
1. Documents tab → Upload related documents
2. Check duplicates periodically
3. View coverage report to identify gaps
4. Add more documents based on recommendations

### Workflow 2: Analyzing Documents
1. Q&A tab → Enable Query Expansion
2. Enable Re-ranking for better order
3. Enable Verification for critical info
4. Review Sources and Chunks

### Workflow 3: Extracting Insights
1. Ask multiple related questions
2. History tab → Summarize conversation
3. Export tab → Download as Markdown
4. Share with team

### Workflow 4: Performance Optimization
1. Analytics tab → Check Performance Metrics
2. Review Top Queries
3. Generate Coverage Report
4. Read Recommendations
5. Upload suggested document types

---

## 📱 Mobile Access

The interface is fully responsive. Access from any device:
```
http://<your-ip>:5000
```

On same network, or use port forwarding for remote access.

---

## ⚡ Advanced Configuration

Edit `src/config.py` to customize:

```python
# Increase document retrieval
top_k_retrieval: int = 10  # Default: 5

# Stricter confidence threshold
confidence_threshold: float = 0.8  # Default: 0.6

# Larger file uploads
max_upload_size_mb: int = 100  # Default: 50

# Temperature for creativity vs consistency
llm_temperature: float = 0.1  # Lower = consistent, Higher = creative
```

---

## 🎓 Learning Resources

- Check `FEATURES_IMPLEMENTATION.md` for detailed feature documentation
- Review API endpoints for programmatic access
- Explore database tables for custom queries
- Read source code comments for implementation details

---

## 📞 Support

For issues or questions:
1. Check log output in terminal
2. Review `FEATURES_IMPLEMENTATION.md`
3. Check `.env` configuration
4. Verify all dependencies installed

---

## 🎉 You're All Set!

Advanced features are ready to use. Start by:
1. Uploading some documents
2. Asking a question
3. Exploring the analytics
4. Exporting your conversation

Enjoy the enhanced RAG Assistant! 🚀
