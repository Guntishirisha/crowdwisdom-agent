from models import Trader
from ranking import calculate_consistency_score
from agents.classifier_agent import classify_niche


def get_polymarket_traders():
    raw_traders = [
        {
            "id": "pm_1",
            "name": "wallet_alpha",
            "win_rate": 0.68,
            "markets_analyzed": 30,
            "recent_activity_score": 0.80,
            "description": "Strong in politics and election markets"
        },
        {
            "id": "pm_2",
            "name": "wallet_beta",
            "win_rate": 0.75,
            "markets_analyzed": 20,
            "recent_activity_score": 0.70,
            "description": "Performs well in NBA and sports prediction markets"
        },
        {
            "id": "pm_3",
            "name": "wallet_gamma",
            "win_rate": 0.60,
            "markets_analyzed": 40,
            "recent_activity_score": 0.90,
            "description": "Focuses on crypto and bitcoin related markets"
        }
    ]

    traders = []

    for t in raw_traders:
        niche = classify_niche(t["description"])

        score = calculate_consistency_score(
            win_rate=t["win_rate"],
            recent_activity_score=t["recent_activity_score"],
            markets_analyzed=t["markets_analyzed"]
        )

        trader = Trader(
            id=t["id"],
            name=t["name"],
            platform="polymarket",
            niche=niche,
            markets_analyzed=t["markets_analyzed"],
            win_rate=t["win_rate"],
            recent_activity_score=t["recent_activity_score"],
            consistency_score=score,
            notes=t["description"],
            sources=["mock_data"]
        )

        traders.append(trader)

    return traders