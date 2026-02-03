# Hallucination-Free RAG AI Assistant

## Problem Statement

Large Language Models (LLMs) often generate **hallucination responses** - plausible-sounding but factually incorrect information. This poses significant risks:

- **Misinformation**: Users receive false information presented with confidence
- **Loss of Trust**: Unreliable responses undermine user trust in AI systems
- **Liability Issues**: Especially critical in medical, legal, and financial domains
- **Knowledge Limitations**: LLMs have training data cutoff dates and limited context awareness

## Solution: Retrieval-Augmented Generation (RAG)

This project implements a **Hallucination-Free RAG Assistant** that grounds responses in actual documents, significantly reducing hallucinations.

### How It Works

```
User Query
    ↓
Document Retrieval (Vector Search)
    ↓
Context Extraction + Citation
    ↓
LLM Response Generation (Grounded in Context)
    ↓
Confidence Scoring + Source Attribution
    ↓
User Gets Cited Answer with Confidence Metrics
```

## Key Features

### 1. **Document Retrieval Engine**
- Vector-based semantic search using embeddings
- ChromaDB for efficient document storage and retrieval
- Support for multiple document formats (TXT, PDF)
- Configurable chunk size and overlap for optimal retrieval

### 2. **Hallucination Prevention Mechanisms**
- **Context Grounding**: Responses must be based on retrieved documents
- **Source Citation**: Every claim includes source attribution
- **Confidence Scoring**: Tracks how relevant retrieved documents are
- **Refusal on Low Confidence**: Refuses to answer if context insufficient
- **Explicit Prompting**: Instructions to avoid making assumptions

### 3. **Multi-Level Safety**
- **Retrieval Level**: Only relevant documents are used
- **Prompt Level**: LLM is instructed to only use provided context
- **Response Level**: Confidence scores indicate reliability
- **Citation Level**: All information is traceable to sources

### 4. **Flexible API**
- **REST API** for easy integration
- **Batch Processing** for multiple questions
- **Interactive CLI** for direct usage
- **Configurable Parameters** for fine-tuning behavior

## Project Structure

```
rag_project/
├── src/
│   ├── config.py              # Configuration settings
│   ├── document_loader.py     # Load and process documents
│   ├── retrieval_engine.py    # Vector search and retrieval
│   ├── rag_assistant.py       # Main RAG assistant with safety features
│   └── app.py                 # Flask REST API
├── data/
│   ├── documents/             # Place your documents here
│   └── chroma_db/             # Vector database (auto-created)
├── tests/                      # Unit tests
├── examples.py                # Example usage
├── requirements.txt           # Python dependencies
├── .env.example              # Environment template
└── README.md                 # Documentation
```

## Installation

### Prerequisites
- Python 3.8+
- pip package manager
- OpenAI API key (for LLM functionality)

### Setup Steps

1. **Clone/Create Project**
   ```bash
   cd rag_project
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

4. **Prepare Documents**
   - Place your documents in `data/documents/` folder
   - Supported formats: `.txt`, `.pdf`

## Usage

### Method 1: Interactive CLI

```bash
python examples.py
```

Follow the interactive prompts to load documents and ask questions.

### Method 2: REST API

```bash
python src/app.py
```

API endpoints:

- **POST /ask** - Answer a single question
  ```bash
  curl -X POST http://localhost:5000/ask \
    -H "Content-Type: application/json" \
    -d '{"question": "What is machine learning?"}'
  ```

- **POST /load-documents** - Load documents from directory
  ```bash
  curl -X POST http://localhost:5000/load-documents \
    -H "Content-Type: application/json" \
    -d '{"directory_path": "./data/documents"}'
  ```

- **POST /batch-ask** - Answer multiple questions
  ```bash
  curl -X POST http://localhost:5000/batch-ask \
    -H "Content-Type: application/json" \
    -d '{"questions": ["Q1?", "Q2?", "Q3?"]}'
  ```

- **GET /info** - Assistant information
  ```bash
  curl http://localhost:5000/info
  ```

### Method 3: Programmatic Usage

```python
from src.rag_assistant import HALFreeRAGAssistant
from src.document_loader import DocumentLoader

# Initialize
assistant = HALFreeRAGAssistant()

# Load documents
loader = DocumentLoader()
documents = loader.load_and_process("./data/documents")
assistant.retriever.add_documents(documents)

# Ask question
result = assistant.answer_question("What is machine learning?")

print(result['answer'])
print(f"Confidence: {result['confidence_score']:.1%}")
print(f"Sources: {result['sources']}")
```

## Configuration

Edit `.env` file to customize:

```
# Model Selection
OPENAI_API_KEY=your_key_here
LLM_MODEL=gpt-3.5-turbo
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Retrieval Settings
TOP_K_RETRIEVAL=5          # Number of documents to retrieve
CHUNK_SIZE=500             # Document chunk size
CHUNK_OVERLAP=50           # Overlap between chunks

# Safety Settings
CONFIDENCE_THRESHOLD=0.6   # Minimum confidence for answering
```

## Response Format

```json
{
  "question": "What is machine learning?",
  "answer": "Machine learning is a subset of artificial intelligence...",
  "sources": ["ai_ml_overview.txt"],
  "confidence_score": 0.85,
  "has_sufficient_context": true,
  "retrieved_documents_count": 3,
  "status": "grounded"
}
```

## Advantages Over Standard LLMs

| Aspect | Standard LLM | RAG Assistant |
|--------|-------------|---------------|
| **Hallucination Risk** | High | Low - grounded in documents |
| **Factual Accuracy** | Depends on training data | Verified against source documents |
| **Source Traceability** | Not available | Full citation of sources |
| **Confidence Indication** | Not available | Explicit confidence scores |
| **Knowledge Currency** | Outdated (cutoff date) | Current (uses provided documents) |
| **Customization** | Limited | Full control via document set |
| **Refusal Mechanism** | Absent | Explicit refusal on low confidence |

## Example Responses

### Grounded Response (High Confidence)
```
Q: What is machine learning?
A: Machine learning is a subset of Artificial Intelligence that enables systems 
   to learn from data and improve their performance on tasks without being explicitly 
   programmed. Machine learning algorithms use historical data to make predictions 
   and decisions.
   
Confidence: 92%
Status: grounded
Sources: ai_ml_overview.txt
```

### Low Confidence Response
```
Q: What is quantum computing?
A: I don't have enough information in the provided documents to accurately answer 
   this question about quantum computing.
   
Confidence: 15%
Status: low_confidence
⚠️ Warning: Low confidence response. Answer may be incomplete or uncertain.
```

## Testing

Run tests with:
```bash
pytest tests/
```

## Performance Tips

1. **Document Quality**: Ensure source documents are accurate and well-organized
2. **Chunk Size**: Optimize chunk size based on document type (technical docs: smaller, narrative: larger)
3. **Embedding Model**: Larger models give better accuracy but slower retrieval
4. **Top-K Parameter**: More documents increase accuracy but may add noise
5. **Confidence Threshold**: Adjust based on your tolerance for uncertainty

## Limitations and Future Improvements

### Current Limitations
- Requires upfront document preparation
- Only answers questions within document scope
- Embedding quality depends on document relevance
- API rate limits (OpenAI)

### Future Enhancements
- Multi-language support
- Real-time document updates
- Advanced query expansion
- Reasoning chains (chain-of-thought)
- Fallback to web search for missing information
- Fine-tuned embedding models
- Caching for frequent questions

## Contributing

To extend this project:

1. Add new document loaders in `document_loader.py`
2. Implement alternative retrieval methods in `retrieval_engine.py`
3. Enhance safety mechanisms in `rag_assistant.py`
4. Add new API endpoints in `app.py`

## License

MIT License - Feel free to use for research and commercial projects.

## Support & Contact

For issues, questions, or suggestions:
- Check existing documentation
- Review example usage in `examples.py`
- Examine test cases in `tests/`

## References

- **RAG Paper**: "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" (Lewis et al., 2020)
- **LLMs**: OpenAI GPT-3/4 documentation
- **Embeddings**: Sentence Transformers
- **Vector DB**: Chroma documentation

---

**Built with** 🤖 to make AI assistants more reliable and trustworthy.
