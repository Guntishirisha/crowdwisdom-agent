from pydantic import BaseModel
from typing import List
from datetime import datetime


class Trader(BaseModel):
    id: str
    name: str
    platform: str
    niche: str
    markets_analyzed: int
    win_rate: float
    recent_activity_score: float
    consistency_score: float
    notes: str
    sources: List[str]


class Event(BaseModel):
    id: str
    title: str
    category: str
    summary: str
    source_links: List[str]
    tags: List[str]


class Feedback(BaseModel):
    timestamp: datetime
    trader_id: str
    event_id: str
    recommendation: str
    outcome_score: float
    notes: str