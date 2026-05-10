# ✦ AuraSearch — Next-Gen Semantic E-Commerce Engine

> *"Search by vibe, not keywords."*
> 
> AuraSearch bridges human emotion and product inventory using a self-hosted, GPU-accelerated AI pipeline.

---

## 🏗️ Architecture

```
User Input (Vibe Query)
        ↓
  [React + Vite Frontend]  ← Glassmorphism UI, Reasoning Dashboard
        ↓ HTTP POST /api/v1/search
  [FastAPI Backend]
        ↓
  [LLM Service]              ← Llama-3 via Ollama (NVIDIA GPU on Fedora)
  Vibe → {aesthetic_tags, color_palette, mood, refined_text}
        ↓
  [Vector Service]           ← ChromaDB semantic similarity search
  Embeddings: sentence-transformers/all-MiniLM-L6-v2
        ↓
  [Hallucination Guardrail]  ← Category / Gender / Budget hard checks
        ↓
  [Reasoning Engine]         ← Why this product? Match score + explanation
        ↓
  Results with match% + reasoning shown in UI
```

---

## 🚀 Quick Start

### Prerequisites
- Docker + Docker Compose
- Ollama installed on host: https://ollama.ai
- NVIDIA GPU (optional, falls back to CPU)

### 1. Pull LLM Model
```bash
ollama pull llama3
# ya Mistral ke liye:
# ollama pull mistral
```

### 2. Clone & Configure
```bash
git clone <repo>
cd aurasearch
cp .env.example .env
# .env mein apna OLLAMA_BASE_URL check karein
```

### 3. Launch Everything
```bash
docker-compose up -d
```

**Services:**
| Service   | URL                      |
|-----------|--------------------------|
| Frontend  | http://localhost:5173    |
| Backend   | http://localhost:8080    |
| API Docs  | http://localhost:8080/docs |
| ChromaDB  | http://localhost:8000    |

### 4. Seed Demo Products
```bash
# UI mein "⚡ SEED DEMO DATA" button click karein
# Ya directly:
curl -X POST http://localhost:8080/api/v1/products/seed
```

### 5. Search by Vibe!
Try: *"mysterious gothic midnight gala look"*

---

## 🧠 How It Works

### Vibe-to-Vector Pipeline
1. **LLM Decomposition** — Llama-3 breaks "mysterious gothic vibe" into:
   ```json
   {
     "aesthetic_tags": ["gothic", "dark", "mysterious"],
     "color_palette": ["black", "deep crimson", "midnight blue"],
     "mood": "dramatic",
     "refined_search_text": "dark gothic evening wear dramatic silhouette"
   }
   ```

2. **Semantic Search** — The refined text is embedded using `all-MiniLM-L6-v2` and searched against ChromaDB using cosine similarity.

3. **Hallucination Guardrail** — Hard constraint validation:
   - ✅ Category must match (if filter set)
   - ✅ Gender must match
   - ✅ Price must be within budget
   - ❌ Anything else → filtered out

4. **Reasoning Dashboard** — Each result shows:
   - Match score (%)
   - Matching vibe tags
   - Why this product was selected

---

## 📁 Project Structure

```
aurasearch/
├── docker-compose.yml          # One-command deployment
├── .env.example                # Configuration template
│
├── frontend/                   # React + Vite (Port 5173)
│   └── src/
│       ├── components/
│       │   ├── SearchBar.jsx   # Main vibe input + filters
│       │   ├── Card.jsx        # Product card with reasoning
│       │   └── VibePanel.jsx   # AI reasoning dashboard
│       ├── hooks/useSearch.js  # API hook
│       └── pages/SearchPage.jsx
│
├── backend/                    # FastAPI (Port 8080)
│   ├── main.py                 # Entry point
│   ├── api/v1/
│   │   ├── search.py           # POST /search endpoint
│   │   └── products.py        # Ingest + seed endpoints
│   ├── services/
│   │   ├── llm_service.py      # Ollama/Llama-3 integration
│   │   └── vector_service.py  # ChromaDB operations
│   └── utils/
│       └── hallucination_checker.py  # Guardrail logic
│
└── ai_engine/
    └── enrich_and_load.py      # Batch product ingestion script
```

---

## 🔧 Tech Stack

| Component       | Technology                    | Role                          |
|-----------------|-------------------------------|-------------------------------|
| Frontend        | React 18 + Vite               | Cinematic glassmorphism UI    |
| Backend API     | FastAPI + Python 3.11         | Business logic + orchestration|
| Vector DB       | ChromaDB                      | Semantic similarity search    |
| Embeddings      | sentence-transformers         | Text → vectors                |
| LLM             | Llama-3 via Ollama            | Vibe decomposition + tagging  |
| Containers      | Docker + Docker Compose       | Full stack orchestration      |
| GPU             | NVIDIA (Fedora host)          | Accelerated inference         |

---

## 🎯 Hackathon Highlights

- **Zero-Keyword Search** — Pure semantic, context-aware retrieval
- **Self-Hosted AI** — No OpenAI API keys, runs on your NVIDIA GPU
- **Reasoning Transparency** — Every result explains *why* it matched
- **Hallucination Guardrail** — Hard constraints prevent wrong category results
- **Edge-Ready** — Single `docker-compose up` boots everything

---

## 📡 API Reference

### Search
```bash
POST /api/v1/search
{
  "query": "mysterious gothic midnight gala",
  "category": "dresses",    # optional
  "gender": "women",         # optional
  "max_price": 5000,         # optional
  "n_results": 12
}
```

### Ingest Product
```bash
POST /api/v1/products/ingest
{ "name": "...", "category": "...", "description": "...", "price": 999 }
```

### Health Check
```bash
GET /health
```

---

## 🛠️ Development

### Backend hot-reload
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8080
```

### Frontend dev
```bash
cd frontend
npm install
npm run dev
```

### Bulk data loading
```bash
cd ai_engine
python enrich_and_load.py --input data/products.json
```
