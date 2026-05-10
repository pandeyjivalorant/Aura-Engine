import chromadb
import os

# Sahi path set karein (ai_engine folder ke andar chromadb_data)
# Kyunki aap 'data' folder ke andar se run kar rahe hain
db_path = os.path.abspath("../../chromadb_data")
print(f"Searching in: {db_path}")

client = chromadb.PersistentClient(path=db_path)
collection = client.get_or_create_collection(name="aura_search")

# Test Query
query = "something aesthetic for a dark room"
results = collection.query(query_texts=[query], n_results=5)

print(f"\nSearch Results for: '{query}'")
if not results['ids'][0]:
    print("Koi results nahi mile. Check karein ki collection name 'aura_search' hi hai na?")
else:
    for i in range(len(results['ids'][0])):
        title = results['metadatas'][0][i]['title']
        vibes = results['metadatas'][0][i]['vibes']
        print(f"{i+1}. {title} | Vibes: {vibes}")