import chromadb, os, sys
from chromadb.utils import embedding_functions

chroma_client = chromadb.Client()

default_ef = embedding_functions.DefaultEmbeddingFunction()

COLLECTION_NAME = "test_collection"

collection = chroma_client.get_or_create_collection(
    name=COLLECTION_NAME, 
    embedding_function=default_ef
)

# Load documents from external text file
def load_documents_from_file(filepath):
    documents = []
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for idx, line in enumerate(f, start=1):
                line = line.strip()
                if line:
                    documents.append({
                        "id": str(idx),
                        "text": line
                    })
        return documents
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)

file_path = input("\nEnter the path to your document file (or press Enter for default 'documents.txt'): ").strip()

if not file_path:
    file_path = 'documents.txt'

# Check if file exists
if not os.path.exists(file_path):
    print(f"\nError: File '{file_path}' does not exist.")
    print("Please make sure the file is in the correct location.")
    sys.exit(1)

# Load documents from file
documents = load_documents_from_file(file_path)

collection.upsert(
    ids=[doc["id"] for doc in documents],
    documents=[doc["text"] for doc in documents]
)

query_text = input("Enter your search query: ").strip()

if not query_text:
    query_text = "Tell me about machine learning and AI"
    print(f"Using default query: '{query_text}'")

results = collection.query(
    query_texts=[query_text],
    n_results=4
)

for idx, document in enumerate(results["documents"][0], 1):
    doc_id = results["ids"][0][idx-1]
    distance = results["distances"][0][idx-1]
    print(f"\n{idx}. Document ID: {doc_id}")
    print(f"   Content: {document}")
    print(f"   Similarity Score: {1 - distance:.4f} (Distance: {distance:.4f})")
