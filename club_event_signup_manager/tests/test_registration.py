import sys
from datetime import datetime
from pathlib import Path

project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from models import Event, Student, Registration
from storage import JSONStorage
from services import EventManager, RegistrationManager


def clean_test_data():
    data_dir = Path(__file__).parent.parent / "data"
    if data_dir.exists():
        for file in data_dir.glob("*.json"):
            file.unlink()


def test_duplicate_registration():
    """测试防重复报名功能"""
    print("\n=== 测试防重复报名 ===")
    
    storage = JSONStorage()
    event_manager = EventManager(storage)
    registration_manager = RegistrationManager(storage)
    
    event = event_manager.create_event(
        name="测试活动",
        time=datetime(2026, 6, 1, 10, 0),
        location="测试地点",
        max_participants=10
    )
    
    student = Student(name="测试学生", student_id="TEST001")
    storage.save_student(student)
    
    print(f"创建活动: {event.name}, 人数上限: {event.max_participants}")
    print(f"创建学生: {student.name}, 学号: {student.student_id}")
    
    registration = registration_manager.register(event.id, student.student_id)
    print(f"✓ 第一次报名成功 (报名ID: {registration.id})")
    
    try:
        registration_manager.register(event.id, student.student_id)
        print("✗ 重复报名成功（应该失败！）")
        assert False, "防重复报名功能失效"
    except ValueError as e:
        print(f"✓ 防重复报名生效: {e}")
        assert "已经报名" in str(e)
    
    print("✓ 防重复报名测试通过!")


def test_capacity_limit():
    """测试防超过人数上限功能"""
    print("\n=== 测试防超过人数上限 ===")
    
    storage = JSONStorage()
    event_manager = EventManager(storage)
    registration_manager = RegistrationManager(storage)
    
    event = event_manager.create_event(
        name="小型活动",
        time=datetime(2026, 6, 1, 10, 0),
        location="小会议室",
        max_participants=2
    )
    
    print(f"创建活动: {event.name}, 人数上限: {event.max_participants}")
    
    for i in range(3):
        student = Student(name=f"学生{i+1}", student_id=f"STU{i+1:03d}")
        storage.save_student(student)
        print(f"创建学生: {student.name}")
    
    for i in range(2):
        student_id = f"STU{i+1:03d}"
        registration = registration_manager.register(event.id, student_id)
        student = storage.get_student(student_id)
        print(f"✓ {student.name} 报名成功")
    
    event_after = event_manager.get_event(event.id)
    print(f"活动当前状态: {event_after.current_participants}/{event_after.max_participants}")
    assert event_after.is_full() is True
    print("✓ 活动已报满")
    
    try:
        registration_manager.register(event.id, "STU003")
        print("✗ 超限报名成功（应该失败！）")
        assert False, "防超限报名功能失效"
    except ValueError as e:
        print(f"✓ 防超限报名生效: {e}")
        assert "已报满" in str(e)
    
    print("✓ 防超过人数上限测试通过!")


def test_cancel_registration():
    """测试取消报名功能"""
    print("\n=== 测试取消报名 ===")
    
    storage = JSONStorage()
    event_manager = EventManager(storage)
    registration_manager = RegistrationManager(storage)
    
    event = event_manager.create_event(
        name="测试活动",
        time=datetime(2026, 6, 1, 10, 0),
        location="测试地点",
        max_participants=5
    )
    
    student = Student(name="测试学生", student_id="TEST001")
    storage.save_student(student)
    
    print(f"创建活动: {event.name}")
    print(f"创建学生: {student.name}")
    
    registration_manager.register(event.id, student.student_id)
    print(f"✓ 报名成功")
    
    event_after = event_manager.get_event(event.id)
    print(f"报名后活动人数: {event_after.current_participants}")
    assert event_after.current_participants == 1
    
    success = registration_manager.cancel_registration(event.id, student.student_id)
    print(f"✓ 取消报名成功: {success}")
    assert success is True
    
    event_after_cancel = event_manager.get_event(event.id)
    print(f"取消报名后活动人数: {event_after_cancel.current_participants}")
    assert event_after_cancel.current_participants == 0
    
    is_registered = registration_manager.is_registered(event.id, student.student_id)
    print(f"验证报名状态: {is_registered}")
    assert is_registered is False
    
    print("✓ 取消报名测试通过!")


def run_all_tests():
    print("=" * 60)
    print("社团活动报名管理系统 - 测试套件")
    print("=" * 60)
    
    clean_test_data()
    
    try:
        test_duplicate_registration()
        test_capacity_limit()
        test_cancel_registration()
        
        print("\n" + "=" * 60)
        print("✓ 所有测试通过!")
        print("=" * 60)
        
    except AssertionError as e:
        print(f"\n✗ 测试失败: {e}")
        raise
    except Exception as e:
        print(f"\n✗ 发生错误: {e}")
        raise


if __name__ == "__main__":
    run_all_tests()
