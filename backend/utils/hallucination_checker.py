"""
AuraSearch – Hallucination Guardrail
Yeh module verify karta hai ki retrieved product actually
user ke core constraints (category, gender, budget) se match karta hai.

Iss layer ke bina, "gothic gown" search karne par
ek "gothic keychain" bhi aa sakta tha – yeh galat hai!
"""
from loguru import logger


def check_hard_constraints(
    product: dict,
    user_filters: dict,
    original_query: str,
) -> tuple[bool, list[str]]:
    """
    Hard constraint validation.
    Returns (passed: bool, reasons: list[str])
    """
    failed_reasons = []

    # Budget constraint
    if user_filters.get("max_price"):
        if product["price"] > user_filters["max_price"]:
            failed_reasons.append(
                f"Price ₹{product['price']} exceeds budget ₹{user_filters['max_price']}"
            )

    # Category constraint
    if user_filters.get("category"):
        expected = user_filters["category"].lower()
        actual = product.get("category", "").lower()
        if expected and expected not in actual and actual not in expected:
            failed_reasons.append(
                f"Category mismatch: expected '{expected}', got '{actual}'"
            )

    # Gender constraint
    if user_filters.get("gender"):
        expected_gender = user_filters["gender"].lower()
        product_gender = product.get("gender", "unisex").lower()
        if product_gender != "unisex" and product_gender != expected_gender:
            failed_reasons.append(
                f"Gender mismatch: expected '{expected_gender}', got '{product_gender}'"
            )

    passed = len(failed_reasons) == 0
    if not passed:
        logger.debug(
            f"Product '{product['name']}' failed guardrail: {failed_reasons}"
        )

    return passed, failed_reasons


def compute_reasoning(product: dict, decomposed_vibe: dict) -> dict:
    """
    User ko explain karna ki yeh product kyun select hua.
    'Reasoning Dashboard' ke liye data generate karta hai.
    """
    match_score = product.get("match_score", 0)
    product_vibe_tags = set(t.lower() for t in product.get("vibe_tags", []))
    query_aesthetic_tags = set(t.lower() for t in decomposed_vibe.get("aesthetic_tags", []))
    query_style_keywords = set(t.lower() for t in decomposed_vibe.get("style_keywords", []))

    # Find common tags between query and product
    matching_tags = list(product_vibe_tags & (query_aesthetic_tags | query_style_keywords))

    # Build human-readable reasoning sentence
    if match_score >= 85:
        strength = "Excellent"
        strength_emoji = "🔥"
    elif match_score >= 70:
        strength = "Strong"
        strength_emoji = "✨"
    elif match_score >= 55:
        strength = "Good"
        strength_emoji = "👍"
    else:
        strength = "Partial"
        strength_emoji = "💡"

    reasoning_parts = []

    if product.get("aesthetic"):
        reasoning_parts.append(f"'{product['aesthetic']}' aesthetic se match karta hai")

    if matching_tags:
        tag_str = ", ".join(f"'{t}'" for t in matching_tags[:3])
        reasoning_parts.append(f"tags {tag_str} se overlap hai")

    if product.get("mood") and decomposed_vibe.get("mood"):
        if product["mood"].lower() in decomposed_vibe["mood"].lower() or \
           decomposed_vibe["mood"].lower() in product["mood"].lower():
            reasoning_parts.append(f"mood '{product['mood']}' align hai")

    if not reasoning_parts:
        reasoning_parts.append(f"semantic similarity {match_score}% hai")

    reasoning_text = f"{strength_emoji} {strength} match ({match_score}%): " + "; ".join(reasoning_parts)

    return {
        "match_score": match_score,
        "strength": strength,
        "matching_tags": matching_tags,
        "reasoning_text": reasoning_text,
        "aesthetic_alignment": product.get("aesthetic", ""),
        "mood_alignment": product.get("mood", ""),
    }


def apply_guardrails(
    products: list[dict],
    user_filters: dict,
    decomposed_vibe: dict,
    original_query: str,
) -> list[dict]:
    """
    Full pipeline:
    1. Hard constraint check (category, budget, gender)
    2. Reasoning computation
    3. Return filtered + annotated products
    """
    passed_products = []

    for product in products:
        passed, failed_reasons = check_hard_constraints(product, user_filters, original_query)

        if passed:
            reasoning = compute_reasoning(product, decomposed_vibe)
            product["reasoning"] = reasoning
            passed_products.append(product)
        else:
            logger.info(f"Filtered out '{product['name']}': {failed_reasons}")

    logger.info(
        f"Guardrail result: {len(passed_products)}/{len(products)} products passed"
    )
    return passed_products
