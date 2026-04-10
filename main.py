from agents.polymarket_agent import get_polymarket_traders
from agents.kalshi_agent import get_kalshi_traders
from agents.enrichment_agent import enrich_event
from agents.chat_agent import answer_question
from agents.feedback_agent import record_feedback
from storage import save_traders, load_events, save_events


def run_demo():
    print("Fetching traders from Polymarket...")
    polymarket_traders = get_polymarket_traders()

    print("Fetching traders from Kalshi...")
    kalshi_traders = get_kalshi_traders()

    all_traders = polymarket_traders + kalshi_traders
    save_traders(all_traders)
    print(f"Saved {len(all_traders)} traders to data/traders.json")

    print("\nEnriching event...")
    event = enrich_event("Will Biden win the election?")
    events = load_events()
    events.append(event)
    save_events(events)
    print("Saved enriched event to data/events.json")

    print("\nQuestion 1:")
    print(answer_question("Which trader is strongest in politics?"))

    print("\nQuestion 2:")
    print(answer_question("Which trader should I copy for this event?"))

    print("\nQuestion 3:")
    print(answer_question("Compare top traders"))

    print("\nRecording feedback...")
    feedback = record_feedback(
        trader_id="pm_1",
        event_id="event_1",
        recommendation="copy",
        outcome_score=0.8,
        notes="This recommendation performed well in the test scenario."
    )
    print("Feedback saved successfully!")
    print(feedback)


if __name__ == "__main__":
    run_demo()