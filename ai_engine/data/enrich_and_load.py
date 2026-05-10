import json
import chromadb
from ollama import Client

# 1. ChromaDB aur Ollama setup
# Data piche 'chromadb_data' folder mein save hoga
chroma_client = chromadb.PersistentClient(path="../chromadb_data")
collection = chroma_client.get_or_create_collection(name="aura_search")
ollama_client = Client(host='http://localhost:11434')

def extract_vibes(title):
    """LLM se aesthetic vibes nikalne ke liye"""
    prompt = f"Product: {title}\nReturn 3 style keywords (vibes) like 'minimalist, dark, retro'. Only return keywords."
    try:
        response = ollama_client.generate(model='llama3', prompt=prompt)
        return response['response'].strip()
    except:
        return "modern, stylish, trendy"

# 2. JSON data load karein
with open('products.json', 'r') as f:
    products = json.load(f)

print(f"Starting ingestion for {len(products)} products...")

# 3. Processing Loop
for i, p in enumerate(products):
    title = p['TITLE']
    pid = str(p['PRODUCT_ID'])
    
    # Vibes nikalna
    vibes = extract_vibes(title)
    
    # ChromaDB mein add karna
    # Hum title aur vibes dono ko merge karke 'document' banate hain search ke liye
    collection.add(
        documents=[f"{title} {vibes}"],
        metadatas=[{"title": title, "vibes": vibes}],
        ids=[pid]
    )
    
    if i % 10 == 0:
        print(f"✅ Processed {i}/{len(products)} products...")

print("\n🔥 BINGO! Vector DB is ready with 1000 products.")