import json
from pathlib import Path
from typing import List
from models import Trader, Event, Feedback

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

TRADERS_FILE = DATA_DIR / "traders.json"
EVENTS_FILE = DATA_DIR / "events.json"
FEEDBACK_FILE = DATA_DIR / "feedback.json"


def _read_json(file_path: Path):
    if not file_path.exists():
        return []

    with open(file_path, "r", encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []


def _write_json(file_path: Path, data):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, default=str)


def load_traders() -> List[Trader]:
    data = _read_json(TRADERS_FILE)
    return [Trader(**item) for item in data]


def save_traders(traders: List[Trader]):
    data = [trader.model_dump() for trader in traders]
    _write_json(TRADERS_FILE, data)


def load_events() -> List[Event]:
    data = _read_json(EVENTS_FILE)
    return [Event(**item) for item in data]


def save_events(events: List[Event]):
    data = [event.model_dump() for event in events]
    _write_json(EVENTS_FILE, data)


def load_feedback() -> List[Feedback]:
    data = _read_json(FEEDBACK_FILE)
    return [Feedback(**item) for item in data]


def save_feedback(feedback_items: List[Feedback]):
    data = [item.model_dump() for item in feedback_items]
    _write_json(FEEDBACK_FILE, data)