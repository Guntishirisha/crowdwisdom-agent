from storage import load_traders, load_events


def answer_question(question: str) -> str:
    question_lower = question.lower()

    traders = load_traders()
    events = load_events()

    if not traders:
        return "No trader data available."

    if "strongest" in question_lower and "politics" in question_lower:
        politics_traders = [t for t in traders if t.niche == "politics"]

        if not politics_traders:
            return "No politics traders found."

        best_trader = max(politics_traders, key=lambda t: t.consistency_score)

        return (
            f"The strongest politics trader is {best_trader.name} "
            f"from {best_trader.platform} with consistency score {best_trader.consistency_score}."
        )

    if "copy" in question_lower and events:
        event = events[-1]

        matching_traders = [t for t in traders if t.niche == event.category]

        if not matching_traders:
            return f"No matching traders found for event category: {event.category}."

        best_trader = max(matching_traders, key=lambda t: t.consistency_score)

        return (
            f"For the event '{event.title}', you may consider copying {best_trader.name} "
            f"from {best_trader.platform}, because this trader matches the {event.category} niche "
            f"and has consistency score {best_trader.consistency_score}."
        )

    if "compare" in question_lower:
        if len(traders) < 2:
            return "Not enough traders available for comparison."

        sorted_traders = sorted(traders, key=lambda t: t.consistency_score, reverse=True)

        top_1 = sorted_traders[0]
        top_2 = sorted_traders[1]

        return (
            f"Top comparison: {top_1.name} ({top_1.platform}) score {top_1.consistency_score} "
            f"vs {top_2.name} ({top_2.platform}) score {top_2.consistency_score}."
        )

    return "I can answer questions about strongest traders, copying traders for events, or comparing traders."