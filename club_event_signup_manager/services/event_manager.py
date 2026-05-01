from datetime import datetime
from typing import List, Optional

from models import Event
from storage import JSONStorage


class EventManager:
    def __init__(self, storage: JSONStorage = None):
        self.storage = storage or JSONStorage()
    
    def create_event(
        self,
        name: str,
        time: datetime,
        location: str,
        max_participants: int
    ) -> Event:
        if max_participants <= 0:
            raise ValueError("人数上限必须大于0")
        
        event = Event(
            name=name,
            time=time,
            location=location,
            max_participants=max_participants
        )
        self.storage.save_event(event)
        return event
    
    def get_event(self, event_id: str) -> Optional[Event]:
        return self.storage.get_event(event_id)
    
    def get_all_events(self) -> List[Event]:
        return self.storage.get_all_events()
    
    def update_event(
        self,
        event_id: str,
        name: str = None,
        time: datetime = None,
        location: str = None,
        max_participants: int = None
    ) -> Optional[Event]:
        event = self.storage.get_event(event_id)
        if not event:
            return None
        
        if name is not None:
            event.name = name
        if time is not None:
            event.time = time
        if location is not None:
            event.location = location
        if max_participants is not None:
            if max_participants < event.current_participants:
                raise ValueError(f"新的人数上限({max_participants})不能小于当前已报名人数({event.current_participants})")
            event.max_participants = max_participants
        
        self.storage.save_event(event)
        return event
    
    def delete_event(self, event_id: str) -> bool:
        event = self.storage.get_event(event_id)
        if not event:
            return False
        
        self.storage.delete_registrations_by_event(event_id)
        return self.storage.delete_event(event_id)
    
    def get_available_events(self) -> List[Event]:
        events = self.storage.get_all_events()
        return [event for event in events if not event.is_full()]
    
    def get_full_events(self) -> List[Event]:
        events = self.storage.get_all_events()
        return [event for event in events if event.is_full()]
