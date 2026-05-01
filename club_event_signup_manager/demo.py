import sys
import os
from datetime import datetime
from pathlib import Path

project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from models import Event, Student, Registration
from storage import JSONStorage
from services import EventManager, RegistrationManager


def clean_test_data():
    data_dir = Path(__file__).parent / "data"
    if data_dir.exists():
        for file in data_dir.glob("*.json"):
            file.unlink()


def main():
    clean_test_data()
    
    storage = JSONStorage()
    event_manager = EventManager(storage)
    registration_manager = RegistrationManager(storage)
    
    print("=" * 50)
    print("社团活动报名管理系统 - 演示")
    print("=" * 50)
    
    print("\n--- 创建活动 ---")
    event1 = event_manager.create_event(
        name="程序设计竞赛",
        time=datetime(2026, 5, 15, 14, 0),
        location="教学楼A101",
        max_participants=5
    )
    print(f"活动创建成功: {event1.name} (ID: {event1.id})")
    
    event2 = event_manager.create_event(
        name="人工智能讲座",
        time=datetime(2026, 5, 20, 19, 0),
        location="图书馆报告厅",
        max_participants=30
    )
    print(f"活动创建成功: {event2.name} (ID: {event2.id})")
    
    print("\n--- 创建学生 ---")
    students_data = [
        {"name": "张三", "student_id": "2023001"},
        {"name": "李四", "student_id": "2023002"},
        {"name": "王五", "student_id": "2023003"},
        {"name": "赵六", "student_id": "2023004"},
        {"name": "钱七", "student_id": "2023005"},
        {"name": "孙八", "student_id": "2023006"},
    ]
    
    students = []
    for data in students_data:
        student = Student(**data)
        storage.save_student(student)
        students.append(student)
        print(f"学生创建成功: {student.name} (学号: {student.student_id})")
    
    print("\n--- 学生报名活动 ---")
    print(f"\n活动 '{event1.name}' 初始状态: 已报名 {event1.current_participants}/{event1.max_participants}")
    
    for i, student in enumerate(students[:5]):
        try:
            registration = registration_manager.register(event1.id, student.student_id)
            print(f"✓ {student.name} 报名成功 (报名ID: {registration.id})")
        except ValueError as e:
            print(f"✗ {student.name} 报名失败: {e}")
    
    event1_updated = event_manager.get_event(event1.id)
    print(f"\n活动 '{event1.name}' 报名后状态: 已报名 {event1_updated.current_participants}/{event1_updated.max_participants}")
    
    print("\n--- 测试防重复报名 ---")
    try:
        registration_manager.register(event1.id, students[0].student_id)
        print(f"✓ {students[0].name} 再次报名成功 (应该失败!)")
    except ValueError as e:
        print(f"✓ 防重复报名生效: {e}")
    
    print("\n--- 测试防超过人数上限 ---")
    try:
        registration_manager.register(event1.id, students[5].student_id)
        print(f"✓ {students[5].name} 报名成功 (应该失败!)")
    except ValueError as e:
        print(f"✓ 防超限报名生效: {e}")
    
    print("\n--- 取消报名 ---")
    try:
        success = registration_manager.cancel_registration(event1.id, students[0].student_id)
        if success:
            print(f"✓ {students[0].name} 取消报名成功")
        else:
            print(f"✗ {students[0].name} 取消报名失败")
    except ValueError as e:
        print(f"✗ 取消报名失败: {e}")
    
    event1_updated = event_manager.get_event(event1.id)
    print(f"\n活动 '{event1.name}' 取消报名后状态: 已报名 {event1_updated.current_participants}/{event1_updated.max_participants}")
    
    print("\n--- 查看活动参与人员 ---")
    participants = registration_manager.get_event_participants(event1.id)
    print(f"活动 '{event1.name}' 的参与人员:")
    for p in participants:
        print(f"  - {p.name} (学号: {p.student_id})")
    
    print("\n--- 查看学生报名的活动 ---")
    student_events = registration_manager.get_student_events(students[1].student_id)
    print(f"{students[1].name} 报名的活动:")
    for e in student_events:
        print(f"  - {e.name} ({e.time.strftime('%Y-%m-%d %H:%M')})")
    
    print("\n--- 查看所有活动 ---")
    all_events = event_manager.get_all_events()
    for e in all_events:
        status = "已满" if e.is_full() else "可报名"
        print(f"  - {e.name}: {e.current_participants}/{e.max_participants} 人 [{status}]")
    
    print("\n" + "=" * 50)
    print("系统演示完成!")
    print("=" * 50)


if __name__ == "__main__":
    main()
