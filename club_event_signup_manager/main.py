import sys
from pathlib import Path

project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from models import Event, Student, Registration
from storage import JSONStorage
from services import EventManager, RegistrationManager

__all__ = [
    'Event',
    'Student', 
    'Registration',
    'JSONStorage',
    'EventManager',
    'RegistrationManager'
]


def main():
    print("=" * 50)
    print("社团活动报名管理系统")
    print("=" * 50)
    print()
    print("可用的运行方式：")
    print()
    print("  1. python demo.py")
    print("     - 运行功能演示，展示完整的系统功能")
    print()
    print("  2. python tests/test_registration.py")
    print("     - 运行测试套件，验证核心功能")
    print()
    print("=" * 50)
    print("提示：推荐先运行 python demo.py 查看系统演示")
    print("=" * 50)


if __name__ == "__main__":
    main()
