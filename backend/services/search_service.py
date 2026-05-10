import chromadb
import os

# __file__ based absolute path — works regardless of CWD
_THIS_DIR = os.path.dirname(os.path.abspath(__file__))
CHROMADB_PATH = os.path.join(_THIS_DIR, "..", "..", "ai_engine", "chromadb_data")
CHROMADB_PATH = os.path.abspath(CHROMADB_PATH)

print(f"[SearchService] ChromaDB path: {CHROMADB_PATH}")

client = chromadb.PersistentClient(path=CHROMADB_PATH)
collection = client.get_or_create_collection(name="aura_search")

def perform_vibe_search(user_query, limit=10):
    """User ki query ke basis par semantic search"""
    results = collection.query(
        query_texts=[user_query],
        n_results=limit
    )

    # Data ko clean format mein convert karein
    output = []
    for i in range(len(results['ids'][0])):
        output.append({
            "id": results['ids'][0][i],
            "title": results['metadatas'][0][i]['title'],
            "vibes": results['metadatas'][0][i]['vibes'],
            "distance": results['distances'][0][i]
        })
    return output