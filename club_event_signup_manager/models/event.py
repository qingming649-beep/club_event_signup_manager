from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional
import uuid


@dataclass
class Event:
    name: str
    time: datetime
    location: str
    max_participants: int
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    current_participants: int = field(default=0)
    
    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'name': self.name,
            'time': self.time.strftime('%Y-%m-%d %H:%M:%S'),
            'location': self.location,
            'max_participants': self.max_participants,
            'current_participants': self.current_participants
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Event':
        return cls(
            id=data['id'],
            name=data['name'],
            time=datetime.strptime(data['time'], '%Y-%m-%d %H:%M:%S'),
            location=data['location'],
            max_participants=data['max_participants'],
            current_participants=data.get('current_participants', 0)
        )
    
    def is_full(self) -> bool:
        return self.current_participants >= self.max_participants
    
    def remaining_slots(self) -> int:
        return self.max_participants - self.current_participants
