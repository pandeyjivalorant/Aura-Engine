"""
AuraSearch – FastAPI Backend
Simple GET /api/search?q={query} endpoint using ChromaDB
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from services.search_service import perform_vibe_search

app = FastAPI(title="AuraSearch Backend", version="1.0.0")

# CORS – React frontend se connection allow karna
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "AuraSearch Backend is live! 🚀"}


@app.get("/api/search")
def search(q: str = ""):
    """
    Semantic vibe search endpoint.
    Example: /api/search?q=dark aesthetic room
    """
    if not q.strip():
        return {"results": []}

    results = perform_vibe_search(q.strip())
    return {"results": results}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
