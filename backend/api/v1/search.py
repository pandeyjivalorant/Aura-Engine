"""
AuraSearch – Search API v1
POST /api/v1/search  → Main vibe search endpoint
"""
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from loguru import logger

from services.llm_service import LLMService
from services.vector_service import VectorService
from utils.hallucination_checker import apply_guardrails

router = APIRouter()


# ── Request / Response Models ──────────────────────────────────────────────────

class SearchRequest(BaseModel):
    query: str = Field(..., min_length=2, max_length=500, description="Natural language vibe query")
    category: Optional[str] = Field(None, description="Filter by category (e.g., 'dresses', 'shoes')")
    gender: Optional[str] = Field(None, description="Filter: 'men', 'women', 'unisex'")
    max_price: Optional[float] = Field(None, description="Maximum price budget")
    n_results: int = Field(default=12, ge=1, le=50)

class ReasoningModel(BaseModel):
    match_score: float
    strength: str
    matching_tags: list[str]
    reasoning_text: str
    aesthetic_alignment: str
    mood_alignment: str

class ProductResult(BaseModel):
    id: str
    name: str
    category: str
    price: float
    image_url: str
    aesthetic: str
    mood: str
    vibe_tags: list[str]
    occasions: list[str]
    rating: float
    brand: str
    gender: str
    match_score: float
    reasoning: ReasoningModel

class DecomposedVibe(BaseModel):
    aesthetic_tags: list[str]
    color_palette: list[str]
    style_keywords: list[str]
    occasion: str
    mood: str
    refined_search_text: str

class SearchResponse(BaseModel):
    query: str
    decomposed_vibe: DecomposedVibe
    total_results: int
    filtered_by_guardrail: int
    products: list[ProductResult]
    llm_available: bool


# ── Dependencies ───────────────────────────────────────────────────────────────

def get_llm_service() -> LLMService:
    from main import llm_service
    return llm_service

def get_vector_service() -> VectorService:
    from main import vector_service
    return vector_service


# ── Endpoints ──────────────────────────────────────────────────────────────────

@router.post("/search", response_model=SearchResponse)
async def vibe_search(
    req: SearchRequest,
    llm: LLMService = Depends(get_llm_service),
    vector: VectorService = Depends(get_vector_service),
):
    """
    AuraSearch ka core endpoint.
    
    Flow:
    1. LLM se vibe query decompose karo
    2. Refined text se ChromaDB mein semantic search karo
    3. Hallucination guardrail apply karo (category/gender/budget check)
    4. Reasoning annotate karo aur return karo
    """
    logger.info(f"Search request: '{req.query}' | filters={req.category, req.gender, req.max_price}")

    try:
        # Step 1: Decompose vibe
        llm_available = await llm.check_ollama_health()
        decomposed = await llm.decompose_vibe_query(req.query)
        logger.debug(f"Decomposed vibe: {decomposed}")

        # Step 2: Semantic search in ChromaDB
        filters = {
            "category": req.category,
            "gender": req.gender,
            "max_price": req.max_price,
        }
        raw_results = await vector.semantic_search(
            refined_query=decomposed.get("refined_search_text", req.query),
            n_results=req.n_results + 10,  # Extra buffer for guardrail filtering
            filters={k: v for k, v in filters.items() if v is not None},
        )

        pre_guardrail_count = len(raw_results)

        # Step 3: Apply hallucination guardrails
        filtered = apply_guardrails(
            products=raw_results,
            user_filters=filters,
            decomposed_vibe=decomposed,
            original_query=req.query,
        )

        # Trim to requested n_results
        final_results = filtered[:req.n_results]

        return SearchResponse(
            query=req.query,
            decomposed_vibe=DecomposedVibe(**decomposed),
            total_results=len(final_results),
            filtered_by_guardrail=pre_guardrail_count - len(filtered),
            products=final_results,
            llm_available=llm_available,
        )

    except Exception as e:
        logger.exception(f"Search failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))
