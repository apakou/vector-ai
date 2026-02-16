# Vector AI Document Search

A simple vector-based document search application using ChromaDB for semantic search.

## Features

- Load documents from any text file
- Interactive user interface to specify custom document files
- Semantic search using vector embeddings
- Custom query input
- Similarity scoring for search results

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the application:
```bash
python3 app.py
```

2. When prompted, enter the path to your document file:
   - Press Enter to use the default `documents.txt`
   - Or provide a custom file path (e.g., `my_documents.txt`, `/path/to/file.txt`)

3. Enter your search query when prompted

## Document Format

Documents should be in a text file with **one document per line**. Example:

```
Python is a high-level programming language known for its simplicity and readability.
Machine learning is a subset of artificial intelligence that enables computers to learn from data.
Vector databases are specialized databases optimized for storing and querying high-dimensional vectors.
```

## Example

```
==================================================
Vector AI Document Search
==================================================

Enter the path to your document file (or press Enter for default 'documents.txt'): 

Loading documents from 'documents.txt'...
✓ Successfully loaded 5 documents from file

Indexing documents into vector database...
✓ Documents indexed successfully

==================================================
Enter your search query: What is machine learning?

Searching for: 'What is machine learning?'...
--------------------------------------------------

Top 4 Results:
==================================================

1. Document ID: 2
   Content: Machine learning is a subset of artificial intelligence that enables computers to learn from data.
   Similarity Score: 0.8234 (Distance: 0.1766)

...
```

## How It Works

1. The application loads documents from a text file
2. Each document is converted into a vector embedding using ChromaDB's default embedding function
3. When you enter a query, it's also converted to a vector
4. The system finds the most similar documents by comparing vector distances
5. Results are ranked by similarity score

## Requirements

- Python 3.7+
- chromadb

## Notes

- The first run may take some time as ChromaDB downloads the embedding model
- Documents are temporarily stored in memory (not persisted between runs)
- Each line in your text file is treated as a separate document
