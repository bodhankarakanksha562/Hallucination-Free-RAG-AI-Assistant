# Website - Hallucination-Free RAG Assistant

## 🌐 Web Interface Setup & Running Guide

### Quick Start

The website is now running at: **http://localhost:5000**

## Features

### 1. Dashboard
- Real-time statistics showing:
  - Number of documents loaded
  - Currently configured LLM model
  - Confidence threshold setting

### 2. Document Management
- **Load Documents**: Click to load all documents from `data/documents/` folder
- **Clear Collection**: Remove all documents from the vector database
- **Drag & Drop**: Drag files to the upload area for visual feedback

### 3. Question Answering
- **Single Question**: Ask one question and get grounded responses
- **Real-time Feedback**: 
  - Loading spinner while processing
  - Confidence scores
  - Source attribution
  - Response status

### 4. Batch Processing
- Ask multiple questions at once
- Get answers for all questions simultaneously
- Individual confidence scores for each answer

### 5. Response Display
Shows for each answer:
- **Question**: What was asked
- **Answer**: Grounded response from retrieved documents
- **Confidence Score**: 0-100% indicating reliability
- **Status**: Whether response is grounded or low confidence
- **Sources**: Which documents the answer came from
- **Documents Retrieved**: How many relevant documents were used

## Running the Website

### Option A: Simple Web Version (Recommended for demo)
```bash
cd c:\Users\akank\OneDrive\Desktop\rag_project
.\.venv\Scripts\python.exe src\app_web.py
```

Visit: http://localhost:5000

### Option B: Full RAG Version (Requires ML dependencies)
```bash
# Install all dependencies first
pip install -r requirements.txt

# Then run
.\.venv\Scripts\python.exe src\app.py
```

## Files Structure

```
rag_project/
├── templates/
│   └── index.html           # Main web page
├── static/
│   ├── css/
│   │   └── style.css        # Website styling
│   └── js/
│       └── app.js           # Frontend functionality
├── src/
│   ├── app_web.py           # Web server (no ML deps)
│   └── app.py               # Full API server (with ML)
└── data/
    └── documents/           # Your documents go here
```

## API Endpoints

### Web Routes
- `GET /` - Main web interface

### API Routes
- `GET /health` - Server health check
- `GET /info` - Assistant configuration info
- `POST /ask` - Answer a single question
- `POST /batch-ask` - Answer multiple questions
- `POST /load-documents` - Load documents from folder
- `POST /clear-collection` - Clear all documents

### Example API Usage

**Ask a Question:**
```bash
curl -X POST http://localhost:5000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What is machine learning?"}'
```

**Batch Questions:**
```bash
curl -X POST http://localhost:5000/batch-ask \
  -H "Content-Type: application/json" \
  -d '{"questions": ["Q1?", "Q2?"]}'
```

**Load Documents:**
```bash
curl -X POST http://localhost:5000/load-documents \
  -H "Content-Type: application/json" \
  -d '{"directory_path": "./data/documents"}'
```

## Website Features Explained

### Confidence Scoring
- **High (≥ 70%)**: 🟢 Green - Very reliable answer
- **Medium (50-69%)**: 🟡 Yellow - Somewhat reliable
- **Low (< 50%)**: 🔴 Red - Low confidence, may be incomplete

### Response Statuses
- **grounded**: Answer is based on retrieved documents
- **low_confidence**: Insufficient context available
- **error**: Technical error occurred

### Document Loading
1. Click "Load Documents from Folder"
2. System scans `data/documents/` directory
3. Loads all `.txt` and `.pdf` files
4. Splits into chunks for better retrieval
5. Updates document count on dashboard

## Customization

### Change Document Folder
Edit the `load_documents()` endpoint in app_web.py:
```python
directory_path = data.get("directory_path", "./data/documents")
```

### Change Port
```bash
# In app_web.py, change:
app.run(debug=True, port=8080, host='0.0.0.0')
```

### Customize Styling
Edit `static/css/style.css` to change colors, fonts, and layout

### Add Custom Features
Edit `static/js/app.js` to add more functionality

## Deployment

### Local Network Access
The server binds to `0.0.0.0`, making it accessible from other computers:
```
http://<your-computer-ip>:5000
```

### Docker Deployment
```dockerfile
FROM python:3.10
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "src/app_web.py"]
```

Then run:
```bash
docker build -t rag-assistant .
docker run -p 5000:5000 rag-assistant
```

### Production Deployment
For production, use a WSGI server:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 src.app_web:app
```

## Troubleshooting

### Port Already in Use
```bash
# Find and kill process on port 5000
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### Website Not Loading
1. Check Flask is running: `python -m flask --version`
2. Verify port 5000 is accessible
3. Check browser console for JavaScript errors (F12)
4. Try http://127.0.0.1:5000 instead of localhost

### Documents Not Loading
1. Ensure documents are in `data/documents/`
2. Check file extensions are `.txt` or `.pdf`
3. Click "Load Documents from Folder" button
4. Check browser console for errors

### Responses Are Mock Data
- This is expected with the simple web version (`app_web.py`)
- To get real AI responses:
  1. Set `OPENAI_API_KEY` in `.env`
  2. Install ML packages: `pip install -r requirements.txt`
  3. Run `python src/app.py` instead

## Browser Support

- Chrome/Chromium ✓
- Firefox ✓
- Safari ✓
- Edge ✓
- Mobile browsers ✓ (responsive design)

## Performance Tips

1. **For Best Performance**:
   - Use Chrome or Chromium-based browsers
   - Keep documents under 100MB total
   - Use smaller document chunks (< 1000 tokens)

2. **Faster Responses**:
   - Limit documents loaded to relevant ones only
   - Lower `TOP_K_RETRIEVAL` for faster search
   - Use faster embedding models

3. **Better Accuracy**:
   - Add more high-quality documents
   - Keep documents focused on specific topics
   - Use larger, more accurate embedding models

## Advanced Configuration

### Change Model
In `.env`:
```
LLM_MODEL=gpt-4  # Instead of gpt-3.5-turbo
EMBEDDING_MODEL=all-mpnet-base-v2  # Larger model
```

### Adjust Confidence Threshold
```
CONFIDENCE_THRESHOLD=0.5  # Lower = more answers given
CONFIDENCE_THRESHOLD=0.8  # Higher = fewer but more confident answers
```

### Change Retrieval Settings
```
TOP_K_RETRIEVAL=10  # Return more documents
CHUNK_SIZE=1000     # Larger chunks
CHUNK_OVERLAP=100   # More overlap between chunks
```

## Support

- 📖 See [README.md](../README.md) for full documentation
- 📚 Check [GETTING_STARTED.md](../GETTING_STARTED.md) for setup
- 🔍 Review example code in [examples.py](../examples.py)

---

**Happy question answering!** 🚀
