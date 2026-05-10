"""
AuraSearch – LLM Service
Ollama ke through Llama-3 ya Mistral se:
  1. User ke "vibe query" ko structured attributes mein decompose karna
  2. Products ke liye vibe tags generate karna
"""
import httpx
import json
from loguru import logger
from tenacity import retry, stop_after_attempt, wait_exponential

from core.config import get_settings

settings = get_settings()


VIBE_DECOMPOSE_PROMPT = """You are AuraSearch's Vibe Intelligence Engine. 
A user has entered a natural language search query. Your job is to decompose it into structured product attributes.

User Query: "{query}"

Respond ONLY with a valid JSON object (no markdown, no explanation):
{{
  "aesthetic_tags": ["tag1", "tag2", "tag3"],
  "color_palette": ["color1", "color2"],
  "style_keywords": ["keyword1", "keyword2"],
  "occasion": "string",
  "mood": "string",
  "refined_search_text": "a clean, embedding-friendly description of what to search for"
}}"""


PRODUCT_TAG_PROMPT = """You are AuraSearch's Product Enrichment Engine.
Given a product, generate rich vibe and aesthetic tags for semantic search.

Product Name: {name}
Category: {category}
Description: {description}

Respond ONLY with a valid JSON object (no markdown):
{{
  "vibe_tags": ["tag1", "tag2", "tag3", "tag4", "tag5"],
  "aesthetic": "string describing the aesthetic in 1 phrase",
  "mood": "string",
  "occasions": ["occasion1", "occasion2"],
  "enriched_description": "a rich, semantic description combining product details with vibe context"
}}"""


class LLMService:
    def __init__(self):
        self.base_url = settings.ollama_base_url
        self.model = settings.llm_model
        self.client = httpx.AsyncClient(timeout=60.0)

    async def _generate(self, prompt: str) -> str:
        """Ollama generate endpoint call."""
        try:
            response = await self.client.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": 0.3,
                        "top_p": 0.9,
                    }
                }
            )
            response.raise_for_status()
            return response.json()["response"]
        except httpx.ConnectError:
            logger.warning("Ollama not reachable – using fallback decomposition")
            return None
        except Exception as e:
            logger.error(f"LLM generation error: {e}")
            return None

    @retry(stop=stop_after_attempt(2), wait=wait_exponential(min=1, max=4))
    async def decompose_vibe_query(self, query: str) -> dict:
        """
        User ki vibe query ko structured attributes mein convert karta hai.
        e.g., "mysterious gothic midnight gala" → {aesthetic_tags, color_palette, ...}
        """
        prompt = VIBE_DECOMPOSE_PROMPT.format(query=query)
        raw = await self._generate(prompt)

        if raw is None:
            # Fallback: simple keyword extraction without LLM
            return self._fallback_decompose(query)

        try:
            # Clean potential markdown fences
            raw = raw.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
            return json.loads(raw)
        except json.JSONDecodeError:
            logger.warning(f"LLM returned non-JSON, using fallback. Raw: {raw[:100]}")
            return self._fallback_decompose(query)

    async def enrich_product(self, name: str, category: str, description: str) -> dict:
        """
        Product ko vibe tags se enrich karta hai taaki ChromaDB mein better embeddings ho sakein.
        """
        prompt = PRODUCT_TAG_PROMPT.format(
            name=name, category=category, description=description
        )
        raw = await self._generate(prompt)

        if raw is None:
            return self._fallback_enrich(name, description)

        try:
            raw = raw.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
            return json.loads(raw)
        except json.JSONDecodeError:
            return self._fallback_enrich(name, description)

    def _fallback_decompose(self, query: str) -> dict:
        """LLM unavailable ho toh simple keyword decomposition."""
        words = query.lower().split()
        return {
            "aesthetic_tags": words[:3],
            "color_palette": [],
            "style_keywords": words,
            "occasion": "general",
            "mood": query,
            "refined_search_text": query
        }

    def _fallback_enrich(self, name: str, description: str) -> dict:
        return {
            "vibe_tags": name.lower().split()[:5],
            "aesthetic": "versatile",
            "mood": "neutral",
            "occasions": ["casual", "general"],
            "enriched_description": f"{name}. {description}"
        }

    async def check_ollama_health(self) -> bool:
        """Ollama server online hai ya nahi check karta hai."""
        try:
            resp = await self.client.get(f"{self.base_url}/api/tags", timeout=5.0)
            return resp.status_code == 200
        except Exception:
            return False
