from dataclasses import dataclass, field
from typing import Optional
import uuid


@dataclass
class Student:
    name: str
    student_id: str
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    
    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'name': self.name,
            'student_id': self.student_id
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Student':
        return cls(
            id=data['id'],
            name=data['name'],
            student_id=data['student_id']
        )
