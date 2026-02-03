"""
Example usage of the Hallucination-Free RAG Assistant
"""
from document_loader import DocumentLoader
from rag_assistant import HALFreeRAGAssistant
import os
import json


def main():
    """Main example function"""
    
    print("=" * 70)
    print("Hallucination-Free RAG Assistant - Example Usage")
    print("=" * 70)
    
    # Step 1: Initialize the assistant
    print("\n[Step 1] Initializing RAG Assistant...")
    try:
        assistant = HALFreeRAGAssistant()
        print("✓ Assistant initialized successfully")
    except ValueError as e:
        print(f"✗ Error: {str(e)}")
        print("Please set OPENAI_API_KEY in .env file")
        return
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return
    
    # Step 2: Load documents
    print("\n[Step 2] Loading documents...")
    loader = DocumentLoader()
    
    # Load from data/documents directory
    documents_dir = "./data/documents"
    if os.path.exists(documents_dir):
        documents = loader.load_and_process(documents_dir)
        if documents:
            print(f"✓ Loaded {len(documents)} document chunks")
            
            # Add documents to retriever
            print("\n[Step 3] Adding documents to vector database...")
            assistant.retriever.add_documents(documents)
            print("✓ Documents added to collection")
        else:
            print("⚠ No documents found in ./data/documents/")
            print("  Skipping document loading step")
    else:
        print(f"⚠ Directory {documents_dir} not found")
        print("  Please create sample documents for testing")
    
    # Step 4: Display assistant info
    print("\n[Step 4] Assistant Configuration:")
    info = assistant.get_assistant_info()
    print(json.dumps(info, indent=2))
    
    # Step 5: Interactive question answering
    print("\n[Step 5] Interactive Q&A Session")
    print("-" * 70)
    print("Enter your questions (type 'exit' to quit):")
    print("-" * 70)
    
    while True:
        question = input("\nYour question: ").strip()
        
        if question.lower() == 'exit':
            print("\nExiting...")
            break
        
        if not question:
            print("Please enter a question")
            continue
        
        print("\n📝 Processing your question...")
        result = assistant.answer_question(question)
        
        # Display result
        print("\n" + "=" * 70)
        print("ANSWER:")
        print("=" * 70)
        print(result['answer'])
        
        print("\n" + "-" * 70)
        print("METADATA:")
        print("-" * 70)
        print(f"Confidence Score: {result['confidence_score']:.1%}")
        print(f"Status: {result['status']}")
        print(f"Documents Retrieved: {result['retrieved_documents_count']}")
        
        if result['sources']:
            print(f"Sources: {', '.join(result['sources'])}")
        
        if 'warning' in result:
            print(f"\n⚠️ {result['warning']}")
        
        print("=" * 70)


def example_batch_questions():
    """Example of batch question answering"""
    print("\n\n" + "=" * 70)
    print("BATCH QUESTION ANSWERING EXAMPLE")
    print("=" * 70)
    
    assistant = HALFreeRAGAssistant()
    
    questions = [
        "What is machine learning?",
        "Explain neural networks in simple terms",
        "What are the applications of AI?"
    ]
    
    print(f"\nAsking {len(questions)} questions...")
    results = assistant.batch_answer(questions)
    
    for i, result in enumerate(results, 1):
        print(f"\n[{i}] Question: {result['question']}")
        print(f"    Answer: {result['answer'][:100]}...")
        print(f"    Confidence: {result['confidence_score']:.1%}")


if __name__ == "__main__":
    main()
    # Uncomment below to run batch example
    # example_batch_questions()
