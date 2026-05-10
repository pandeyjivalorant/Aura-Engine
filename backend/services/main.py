from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from services.search_service import perform_vibe_search
import uvicorn

app = FastAPI(title="Aura AI Backend")

# React frontend se connection allow karne ke liye CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Aura Backend is live!"}

@app.get("/api/search")
def search(q: str):
    """
    User query parameter 'q' accept karta hai 
    example: /api/search?q=dark aesthetic room
    """
    if not q:
        return {"results": []}
    
    # search_service.py se results fetch karega
    results = perform_vibe_search(q)
    return {"results": results}
    
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)