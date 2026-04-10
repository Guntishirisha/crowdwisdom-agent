from models import Event
from agents.classifier_agent import classify_niche


def enrich_event(query: str) -> Event:
    niche = classify_niche(query)

    event = Event(
        id="event_1",
        title=query,
        category=niche,
        summary=f"Enriched context for event: {query}",
        source_links=["mock_source"],
        tags=[niche, "prediction-market"]
    )

    return event