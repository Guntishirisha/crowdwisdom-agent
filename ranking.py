def calculate_consistency_score(
    win_rate: float,
    recent_activity_score: float,
    markets_analyzed: int
) -> float:
    markets_score = min(markets_analyzed / 50, 1.0)

    score = (
        0.5 * win_rate +
        0.3 * recent_activity_score +
        0.2 * markets_score
    )

    return round(score, 3)