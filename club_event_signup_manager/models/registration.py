from dataclasses import dataclass, field
from datetime import datetime
import uuid


@dataclass
class Registration:
    event_id: str
    student_id: str
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    registered_at: datetime = field(default_factory=datetime.now)
    
    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'event_id': self.event_id,
            'student_id': self.student_id,
            'registered_at': self.registered_at.strftime('%Y-%m-%d %H:%M:%S')
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Registration':
        return cls(
            id=data['id'],
            event_id=data['event_id'],
            student_id=data['student_id'],
            registered_at=datetime.strptime(data['registered_at'], '%Y-%m-%d %H:%M:%S')
        )
