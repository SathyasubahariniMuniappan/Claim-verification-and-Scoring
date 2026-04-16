STATUS_BASE_SCORES = {
    "Supported": 0.75,
    "Uncertain": 0.45,
    "Not Supported": 0.20,
}


def score_claims(status, overlap_count=0, best_relevance_score=0):
    """Assign a confidence score using status plus claim-evidence overlap."""
    base_score = STATUS_BASE_SCORES.get(status, 0.0)
    overlap_bonus = min(overlap_count * 0.03, 0.15)
    relevance_bonus = min(best_relevance_score * 0.02, 0.10)

    if status == "Not Supported":
        return round(min(base_score + min(overlap_bonus, 0.03), 0.30), 2)

    return round(min(base_score + overlap_bonus + relevance_bonus, 0.95), 2)
