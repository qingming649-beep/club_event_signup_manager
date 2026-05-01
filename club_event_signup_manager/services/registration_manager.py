from typing import List, Optional

from models import Event, Student, Registration
from storage import JSONStorage


class RegistrationManager:
    def __init__(self, storage: JSONStorage = None):
        self.storage = storage or JSONStorage()
    
    def register(self, event_id: str, student_id: str) -> Registration:
        event = self.storage.get_event(event_id)
        if not event:
            raise ValueError(f"活动不存在: {event_id}")
        
        student = self.storage.get_student(student_id)
        if not student:
            raise ValueError(f"学生不存在: {student_id}")
        
        existing_registration = self.storage.get_registration_by_event_and_student(
            event_id, student_id
        )
        if existing_registration:
            raise ValueError(f"学生 {student.name} 已经报名了活动 {event.name}")
        
        if event.is_full():
            raise ValueError(f"活动 {event.name} 已报满")
        
        registration = Registration(event_id=event_id, student_id=student_id)
        self.storage.save_registration(registration)
        
        event.current_participants += 1
        self.storage.save_event(event)
        
        return registration
    
    def cancel_registration(self, event_id: str, student_id: str) -> bool:
        event = self.storage.get_event(event_id)
        if not event:
            raise ValueError(f"活动不存在: {event_id}")
        
        registration = self.storage.get_registration_by_event_and_student(
            event_id, student_id
        )
        if not registration:
            return False
        
        self.storage.delete_registration(registration.id)
        
        event.current_participants = max(0, event.current_participants - 1)
        self.storage.save_event(event)
        
        return True
    
    def get_registrations_by_event(self, event_id: str) -> List[Registration]:
        event = self.storage.get_event(event_id)
        if not event:
            raise ValueError(f"活动不存在: {event_id}")
        
        return self.storage.get_registrations_by_event(event_id)
    
    def get_registrations_by_student(self, student_id: str) -> List[Registration]:
        student = self.storage.get_student(student_id)
        if not student:
            raise ValueError(f"学生不存在: {student_id}")
        
        return self.storage.get_registrations_by_student(student_id)
    
    def is_registered(self, event_id: str, student_id: str) -> bool:
        registration = self.storage.get_registration_by_event_and_student(
            event_id, student_id
        )
        return registration is not None
    
    def get_event_participants(self, event_id: str) -> List[Student]:
        event = self.storage.get_event(event_id)
        if not event:
            raise ValueError(f"活动不存在: {event_id}")
        
        registrations = self.storage.get_registrations_by_event(event_id)
        students = []
        for reg in registrations:
            student = self.storage.get_student(reg.student_id)
            if student:
                students.append(student)
        
        return students
    
    def get_student_events(self, student_id: str) -> List[Event]:
        student = self.storage.get_student(student_id)
        if not student:
            raise ValueError(f"学生不存在: {student_id}")
        
        registrations = self.storage.get_registrations_by_student(student_id)
        events = []
        for reg in registrations:
            event = self.storage.get_event(reg.event_id)
            if event:
                events.append(event)
        
        return events
