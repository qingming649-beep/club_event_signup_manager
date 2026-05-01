import json
import os
from typing import Any, Dict, List, Optional, Type, TypeVar
from pathlib import Path

from models import Event, Student, Registration

T = TypeVar('T', Event, Student, Registration)


class JSONStorage:
    def __init__(self, data_dir: str = None):
        if data_dir is None:
            data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
        self.data_dir = Path(data_dir)
        self._ensure_data_dir()
        
        self.events_file = self.data_dir / 'events.json'
        self.students_file = self.data_dir / 'students.json'
        self.registrations_file = self.data_dir / 'registrations.json'
        
        self._init_files()
    
    def _ensure_data_dir(self):
        self.data_dir.mkdir(parents=True, exist_ok=True)
    
    def _init_files(self):
        for file_path in [self.events_file, self.students_file, self.registrations_file]:
            if not file_path.exists():
                self._write_json(file_path, [])
    
    def _read_json(self, file_path: Path) -> List[Dict[str, Any]]:
        if not file_path.exists():
            return []
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []
    
    def _write_json(self, file_path: Path, data: List[Dict[str, Any]]):
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def save_event(self, event: Event) -> None:
        events = self._read_json(self.events_file)
        event_dict = event.to_dict()
        
        for i, e in enumerate(events):
            if e['id'] == event.id:
                events[i] = event_dict
                break
        else:
            events.append(event_dict)
        
        self._write_json(self.events_file, events)
    
    def get_event(self, event_id: str) -> Optional[Event]:
        events = self._read_json(self.events_file)
        for event_data in events:
            if event_data['id'] == event_id:
                return Event.from_dict(event_data)
        return None
    
    def get_all_events(self) -> List[Event]:
        events_data = self._read_json(self.events_file)
        return [Event.from_dict(data) for data in events_data]
    
    def delete_event(self, event_id: str) -> bool:
        events = self._read_json(self.events_file)
        new_events = [e for e in events if e['id'] != event_id]
        
        if len(new_events) < len(events):
            self._write_json(self.events_file, new_events)
            return True
        return False
    
    def save_student(self, student: Student) -> None:
        students = self._read_json(self.students_file)
        student_dict = student.to_dict()
        
        for i, s in enumerate(students):
            if s['id'] == student.id:
                students[i] = student_dict
                break
        else:
            students.append(student_dict)
        
        self._write_json(self.students_file, students)
    
    def get_student(self, student_id: str) -> Optional[Student]:
        students = self._read_json(self.students_file)
        for student_data in students:
            if student_data['student_id'] == student_id or student_data['id'] == student_id:
                return Student.from_dict(student_data)
        return None
    
    def get_all_students(self) -> List[Student]:
        students_data = self._read_json(self.students_file)
        return [Student.from_dict(data) for data in students_data]
    
    def save_registration(self, registration: Registration) -> None:
        registrations = self._read_json(self.registrations_file)
        registration_dict = registration.to_dict()
        
        for i, r in enumerate(registrations):
            if r['id'] == registration.id:
                registrations[i] = registration_dict
                break
        else:
            registrations.append(registration_dict)
        
        self._write_json(self.registrations_file, registrations)
    
    def get_registration(self, registration_id: str) -> Optional[Registration]:
        registrations = self._read_json(self.registrations_file)
        for reg_data in registrations:
            if reg_data['id'] == registration_id:
                return Registration.from_dict(reg_data)
        return None
    
    def get_registrations_by_event(self, event_id: str) -> List[Registration]:
        registrations = self._read_json(self.registrations_file)
        return [
            Registration.from_dict(r)
            for r in registrations
            if r['event_id'] == event_id
        ]
    
    def get_registrations_by_student(self, student_id: str) -> List[Registration]:
        registrations = self._read_json(self.registrations_file)
        return [
            Registration.from_dict(r)
            for r in registrations
            if r['student_id'] == student_id
        ]
    
    def get_registration_by_event_and_student(
        self, event_id: str, student_id: str
    ) -> Optional[Registration]:
        registrations = self._read_json(self.registrations_file)
        for reg_data in registrations:
            if reg_data['event_id'] == event_id and reg_data['student_id'] == student_id:
                return Registration.from_dict(reg_data)
        return None
    
    def delete_registration(self, registration_id: str) -> bool:
        registrations = self._read_json(self.registrations_file)
        new_registrations = [r for r in registrations if r['id'] != registration_id]
        
        if len(new_registrations) < len(registrations):
            self._write_json(self.registrations_file, new_registrations)
            return True
        return False
    
    def delete_registrations_by_event(self, event_id: str) -> int:
        registrations = self._read_json(self.registrations_file)
        count = len([r for r in registrations if r['event_id'] == event_id])
        new_registrations = [r for r in registrations if r['event_id'] != event_id]
        self._write_json(self.registrations_file, new_registrations)
        return count
