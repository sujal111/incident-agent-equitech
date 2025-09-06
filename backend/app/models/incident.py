from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class IncidentEvent(BaseModel):
ts: datetime
actor: str
message: str


class Incident(BaseModel):
title: str
description: Optional[str] = None
severity: str = "P3"
status: str = "open"
stakeholders: List[str] = []
vendor_ids: List[str] = []
risk_score: Optional[float] = None
events: List[IncidentEvent] = []
created_at: datetime = Field(default_factory=datetime.utcnow)


