def _normalize_words(text):
    cleaned_text = (
        text.lower()
        .replace(",", " ")
        .replace(".", " ")
        .replace("(", " ")
        .replace(")", " ")
        .replace(":", " ")
    )
    return {word for word in cleaned_text.split() if word}


def verify_claims(claim, evidence_list):
    """Estimate whether the retrieved evidence supports a claim."""
    if not evidence_list:
        return {
            "status": "Uncertain",
            "reason": "No relevant PubMed evidence was found for this claim.",
            "overlap_count": 0,
        }

    claim_keywords = _normalize_words(claim)
    evidence_text = " ".join(
        f"{item['title']} {item.get('abstract', '')}" for item in evidence_list
    )
    evidence_keywords = _normalize_words(evidence_text)
    overlap = len(claim_keywords.intersection(evidence_keywords))
    best_relevance = max((item.get("relevance_score", 0) for item in evidence_list), default=0)

    if overlap >= 4 or best_relevance >= 6:
        return {
            "status": "Supported",
            "reason": (
                f"The claim has strong overlap with the retrieved PubMed evidence "
                f"({overlap} matching keywords, best relevance score {best_relevance})."
            ),
            "overlap_count": overlap,
            "best_relevance_score": best_relevance,
        }
    if overlap >= 2 or best_relevance >= 3:
        return {
            "status": "Uncertain",
            "reason": (
                f"Only partial overlap was found with PubMed evidence "
                f"({overlap} matching keywords, best relevance score {best_relevance})."
            ),
            "overlap_count": overlap,
            "best_relevance_score": best_relevance,
        }

    return {
        "status": "Not Supported",
        "reason": (
            f"The retrieved PubMed evidence is not closely related to the claim "
            f"(matching keywords: {overlap}, best relevance score: {best_relevance})."
        ),
        "overlap_count": overlap,
        "best_relevance_score": best_relevance,
    }
