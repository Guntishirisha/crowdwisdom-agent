from models import Trader
from ranking import calculate_consistency_score


def get_kalshi_traders():
    raw_traders = [
        {
            "id": "ks_1",
            "name": "kalshi_trader_alpha",
            "win_rate": 0.65,
            "markets_analyzed": 25,
            "recent_activity_score": 0.7,
            "niche": "politics"
        },
        {
            "id": "ks_2",
            "name": "kalshi_trader_beta",
            "win_rate": 0.72,
            "markets_analyzed": 15,
            "recent_activity_score": 0.6,
            "niche": "weather"
        },
        {
            "id": "ks_3",
            "name": "kalshi_trader_gamma",
            "win_rate": 0.78,
            "markets_analyzed": 35,
            "recent_activity_score": 0.85,
            "niche": "sports"
        }
    ]

    traders = []

    for t in raw_traders:
        score = calculate_consistency_score(
            win_rate=t["win_rate"],
            recent_activity_score=t["recent_activity_score"],
            markets_analyzed=t["markets_analyzed"]
        )

        trader = Trader(
            id=t["id"],
            name=t["name"],
            platform="kalshi",
            niche=t["niche"],
            markets_analyzed=t["markets_analyzed"],
            win_rate=t["win_rate"],
            recent_activity_score=t["recent_activity_score"],
            consistency_score=score,
            notes="Simulated Kalshi trader data",
            sources=["mock_data"]
        )

        traders.append(trader)

    return traders