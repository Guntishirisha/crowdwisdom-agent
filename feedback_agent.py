from datetime import datetime
from models import Feedback
from storage import load_feedback, save_feedback


def record_feedback(
    trader_id: str,
    event_id: str,
    recommendation: str,
    outcome_score: float,
    notes: str
) -> Feedback:
    feedback = Feedback(
        timestamp=datetime.now(),
        trader_id=trader_id,
        event_id=event_id,
        recommendation=recommendation,
        outcome_score=outcome_score,
        notes=notes
    )

    feedback_items = load_feedback()
    feedback_items.append(feedback)
    save_feedback(feedback_items)

    return feedback