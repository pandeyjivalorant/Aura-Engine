"""
AuraSearch – Vector Service
ChromaDB ke saath CRUD operations:
  - Products ko embed karke store karna
  - Semantic similarity search
  - Collection management
"""
import chromadb
from chromadb.config import Settings as ChromaSettings
from sentence_transformers import SentenceTransformer
from loguru import logger
from typing import Optional
import uuid

from core.config import get_settings

settings = get_settings()


class VectorService:
    def __init__(self):
        self._client: Optional[chromadb.AsyncHttpClient] = None
        self._collection = None
        self._embedder: Optional[SentenceTransformer] = None

    async def initialize(self):
        """ChromaDB connection aur embedding model load karna."""
        logger.info(f"Connecting to ChromaDB at {settings.chroma_host}:{settings.chroma_port}")
        self._client = await chromadb.AsyncHttpClient(
            host=settings.chroma_host,
            port=settings.chroma_port,
            settings=ChromaSettings(anonymized_telemetry=False)
        )

        # Get or create collection
        self._collection = await self._client.get_or_create_collection(
            name=settings.collection_name,
            metadata={"hnsw:space": "cosine"},
        )

        # Load local embedding model (GPU accelerated if available)
        logger.info(f"Loading embedding model: {settings.embedding_model}")
        self._embedder = SentenceTransformer(
            settings.embedding_model,
            device="cuda" if self._is_cuda_available() else "cpu"
        )
        count = await self._collection.count()
        logger.info(f"ChromaDB ready. Collection '{settings.collection_name}' has {count} documents.")

    def _is_cuda_available(self) -> bool:
        try:
            import torch
            return torch.cuda.is_available()
        except ImportError:
            return False

    def _embed(self, texts: list[str]) -> list[list[float]]:
        """Text ko vector mein convert karta hai."""
        embeddings = self._embedder.encode(texts, normalize_embeddings=True)
        return embeddings.tolist()

    async def upsert_product(self, product: dict, enriched: dict) -> str:
        """
        Ek product ko enrich karke ChromaDB mein store karna.
        enriched dict LLMService se aata hai.
        """
        product_id = product.get("id") or str(uuid.uuid4())

        # Build the text that will be embedded
        embed_text = enriched.get("enriched_description", product.get("description", ""))
        vibe_tags_str = " ".join(enriched.get("vibe_tags", []))
        full_embed_text = f"{product['name']} {vibe_tags_str} {embed_text}"

        embedding = self._embed([full_embed_text])[0]

        metadata = {
            "name": product["name"],
            "category": product.get("category", ""),
            "price": float(product.get("price", 0)),
            "image_url": product.get("image_url", ""),
            "aesthetic": enriched.get("aesthetic", ""),
            "mood": enriched.get("mood", ""),
            "vibe_tags": ", ".join(enriched.get("vibe_tags", [])),
            "occasions": ", ".join(enriched.get("occasions", [])),
            "rating": float(product.get("rating", 4.0)),
            "brand": product.get("brand", ""),
            "gender": product.get("gender", "unisex"),
        }

        await self._collection.upsert(
            ids=[product_id],
            embeddings=[embedding],
            documents=[full_embed_text],
            metadatas=[metadata],
        )
        logger.debug(f"Upserted product: {product['name']} (id={product_id})")
        return product_id

    async def semantic_search(
        self,
        refined_query: str,
        n_results: int = 10,
        filters: Optional[dict] = None,
    ) -> list[dict]:
        """
        Refined query string ko embed karke ChromaDB mein similarity search.
        Returns list of products with match scores.
        """
        query_embedding = self._embed([refined_query])[0]

        where_clause = None
        if filters:
            clauses = []
            if filters.get("category"):
                clauses.append({"category": {"$eq": filters["category"]}})
            if filters.get("gender") and filters["gender"] != "unisex":
                clauses.append({"gender": {"$in": [filters["gender"], "unisex"]}})
            if filters.get("max_price"):
                clauses.append({"price": {"$lte": filters["max_price"]}})
            if len(clauses) == 1:
                where_clause = clauses[0]
            elif len(clauses) > 1:
                where_clause = {"$and": clauses}

        results = await self._collection.query(
            query_embeddings=[query_embedding],
            n_results=min(n_results, max(await self._collection.count(), 1)),
            where=where_clause,
            include=["documents", "metadatas", "distances"],
        )

        products = []
        for i, meta in enumerate(results["metadatas"][0]):
            distance = results["distances"][0][i]
            # Cosine distance to similarity percentage
            similarity = round((1 - distance) * 100, 1)
            products.append({
                "id": results["ids"][0][i],
                "name": meta["name"],
                "category": meta.get("category", ""),
                "price": meta.get("price", 0),
                "image_url": meta.get("image_url", ""),
                "aesthetic": meta.get("aesthetic", ""),
                "mood": meta.get("mood", ""),
                "vibe_tags": meta.get("vibe_tags", "").split(", "),
                "occasions": meta.get("occasions", "").split(", "),
                "rating": meta.get("rating", 4.0),
                "brand": meta.get("brand", ""),
                "gender": meta.get("gender", "unisex"),
                "match_score": similarity,
            })

        return sorted(products, key=lambda x: x["match_score"], reverse=True)

    async def get_collection_stats(self) -> dict:
        count = await self._collection.count()
        return {
            "total_products": count,
            "collection_name": settings.collection_name,
            "embedding_model": settings.embedding_model,
            "gpu_enabled": self._is_cuda_available(),
        }

    async def delete_product(self, product_id: str):
        await self._collection.delete(ids=[product_id])
