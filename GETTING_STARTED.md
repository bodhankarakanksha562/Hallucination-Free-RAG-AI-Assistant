# Getting Started with Hallucination-Free RAG Assistant

## Quick Start (5 minutes)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Up Environment
```bash
# Copy example environment file
copy .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk-...
```

### 3. Run Interactive Demo
```bash
python examples.py
```

## Next Steps

### Option A: Use REST API
```bash
python src/app.py
# Then use curl or Postman to interact with endpoints
```

### Option B: Integrate into Your Code
```python
from src.rag_assistant import HALFreeRAGAssistant
from src.document_loader import DocumentLoader

# Initialize
assistant = HALFreeRAGAssistant()
loader = DocumentLoader()

# Load your documents
docs = loader.load_and_process("path/to/documents")
assistant.retriever.add_documents(docs)

# Ask questions
result = assistant.answer_question("Your question here")
print(result['answer'])
```

### Option C: Run Tests
```bash
pytest tests/
```

## Customization

### Add More Documents
1. Place `.txt` or `.pdf` files in `data/documents/`
2. Run `examples.py` and select option to load documents
3. Or use the REST API `/load-documents` endpoint

### Adjust Settings
Edit `.env` to change:
- `TOP_K_RETRIEVAL`: How many documents to consider (default: 5)
- `CONFIDENCE_THRESHOLD`: Minimum confidence to answer (default: 0.6)
- `CHUNK_SIZE`: Document chunk size (default: 500)
- `LLM_MODEL`: Different OpenAI models (gpt-4, gpt-3.5-turbo, etc.)

## Troubleshooting

### "OPENAI_API_KEY not set"
- Make sure you have a valid `.env` file
- Copy from `.env.example` and add your actual API key

### "No documents found"
- Place documents in `data/documents/` folder
- Use example documents already in the folder for testing

### Low confidence scores
- Add more/better quality documents
- Reduce `CONFIDENCE_THRESHOLD` if you want more answers
- Try rephrasing your questions

## Key Features Explained

### 1. Hallucination Prevention
- All answers are grounded in your documents
- LLM is instructed to refuse questions without sufficient context
- Confidence scores show answer reliability

### 2. Source Attribution
- Every answer includes the source document
- Page numbers when available
- Confidence score for each source

### 3. Flexible Retrieval
- Vector-based semantic search (not just keyword matching)
- Configurable number of retrieved documents
- Similarity scores for ranking

### 4. Multiple Interfaces
- Interactive CLI: `python examples.py`
- REST API: `python src/app.py`
- Direct Python integration for custom applications

## Example Interactions

### Good Response (High Confidence)
```
Q: What is machine learning?
A: Machine learning is a subset of Artificial Intelligence that enables 
   systems to learn from data and improve their performance on tasks without 
   being explicitly programmed.

Confidence: 92%
Sources: ai_ml_overview.txt
Status: grounded ✓
```

### Honest Response (Low Confidence)
```
Q: What is quantum computing?
A: I don't have enough information to answer this question accurately.

Confidence: 15%
Status: low_confidence ⚠️
```

## Architecture Overview

```
User Query
    ↓
Retrieval Engine (Vector Search)
    ├─ Converts query to embedding
    ├─ Searches ChromaDB
    └─ Returns top-K similar documents
    ↓
Context Assembly
    ├─ Formats documents with citations
    └─ Calculates confidence score
    ↓
LLM Processing
    ├─ Receives context + query
    ├─ Generates response based ONLY on context
    └─ Refuses if insufficient context
    ↓
Response to User
    ├─ Answer text
    ├─ Confidence score
    ├─ Source citations
    └─ Reliability indicators
```

## Performance Considerations

### Vector Database
- ChromaDB is in-memory by default for fast access
- Persisted to disk in `data/chroma_db/`
- Can handle documents from 1KB to several GB

### Embedding Generation
- Using sentence-transformers (fast, accurate)
- Cached automatically after first load
- ~50MB model size on disk

### LLM Response Time
- Depends on OpenAI API (typically 1-5 seconds)
- Temperature is low (0.2) to reduce hallucination
- Max tokens per response: 1000

## Next: Deploy to Production

See [DEPLOYMENT.md](DEPLOYMENT.md) for:
- Docker containerization
- Cloud deployment (AWS, GCP, Azure)
- Scalability considerations
- Monitoring and logging

## Support & Community

- Found a bug? Check [ISSUES.md](ISSUES.md)
- Have suggestions? See [CONTRIBUTING.md](CONTRIBUTING.md)
- Need help? Check FAQ in [README.md](README.md)

---

Happy question answering! 🚀
