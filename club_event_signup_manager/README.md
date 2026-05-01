# 社团活动报名管理系统

一个基于 Python 的社团活动报名管理系统后端，支持活动创建、学生报名、取消报名等功能，并实现了防重复报名和防超过人数上限的机制。

## 项目结构

```
club_event_signup_manager/
├── __init__.py          # 包初始化
├── main.py              # 程序入口 + 统一导出模块
├── demo.py              # 功能演示脚本
├── README.md            # 本文档
├── data/                # 数据存储目录
│   ├── events.json      # 活动数据
│   ├── students.json    # 学生数据
│   └── registrations.json  # 报名记录
├── tests/               # 测试目录
│   ├── __init__.py
│   └── test_registration.py  # 报名功能测试
├── models/              # 数据模型层
│   ├── __init__.py
│   ├── event.py         # Event 类（活动模型）
│   ├── student.py       # Student 类（学生模型）
│   └── registration.py  # Registration 类（报名记录模型）
├── services/            # 业务逻辑层
│   ├── __init__.py
│   ├── event_manager.py       # EventManager 类（活动管理）
│   └── registration_manager.py  # RegistrationManager 类（报名管理）
└── storage/             # 数据存储层
    ├── __init__.py
    └── json_storage.py  # JSONStorage 类（JSON文件存储）
```

## 入口文件说明

### main.py

**用途**：程序入口 + 统一导出模块

**功能**：
1. 直接运行时显示欢迎信息和可用的运行方式提示
2. 作为模块导入时统一导出所有核心类（Event、Student、Registration、JSONStorage、EventManager、RegistrationManager）

**运行方式**：
```bash
python main.py
```

**效果**：显示系统名称和可用的运行方式提示，引导用户运行 demo.py 或测试脚本

---

### demo.py

**用途**：功能演示脚本

**功能**：
- 创建示例活动（程序设计竞赛、人工智能讲座）
- 创建示例学生（6个学生）
- 演示学生报名流程
- 演示防重复报名机制
- 演示防超过人数上限机制
- 演示取消报名功能
- 演示查询活动参与人员
- 演示查询学生报名的活动

**运行方式**：
```bash
python demo.py
```

**适用场景**：
- 快速了解系统功能
- 演示给他人看
- 验证系统是否正常工作

---

### tests/test_registration.py

**用途**：测试套件

**功能**：
1. **防重复报名测试**：验证同一学生不能重复报名同一活动
2. **防超过人数上限测试**：验证活动报满后无法继续报名
3. **取消报名测试**：验证取消报名后活动人数同步更新

**运行方式**：
```bash
python tests/test_registration.py
```

**适用场景**：
- 验证核心功能是否正常
- 代码修改后回归测试
- 确保防重复报名和防超限机制正常工作

---

## 快速开始

### 第一步：运行入口查看提示

```bash
cd c:\Users\30339\Desktop\club_event_signup_manager
python main.py
```

### 第二步：运行演示查看功能

```bash
python demo.py
```

演示脚本会展示完整的系统功能，包括：
- 创建活动和学生
- 学生报名活动
- 防重复报名验证
- 防超过人数上限验证
- 取消报名
- 查询活动参与人员
- 查询学生报名的活动

### 第三步：运行测试验证功能

```bash
python tests/test_registration.py
```

## 核心功能

### 1. 活动管理

| 功能 | 方法 | 说明 |
|------|------|------|
| 创建活动 | `event_manager.create_event()` | 创建新活动，需指定名称、时间、地点、人数上限 |
| 查询活动 | `event_manager.get_event(event_id)` | 根据活动ID查询活动详情 |
| 查询所有活动 | `event_manager.get_all_events()` | 获取所有活动列表 |
| 更新活动 | `event_manager.update_event()` | 更新活动信息（人数上限不能小于当前已报名人数） |
| 删除活动 | `event_manager.delete_event(event_id)` | 删除活动及相关报名记录 |

### 2. 报名管理

| 功能 | 方法 | 说明 |
|------|------|------|
| 报名 | `registration_manager.register(event_id, student_id)` | 学生报名活动，会检查重复报名和人数上限 |
| 取消报名 | `registration_manager.cancel_registration(event_id, student_id)` | 学生取消已报名的活动 |
| 检查报名状态 | `registration_manager.is_registered(event_id, student_id)` | 检查学生是否已报名某个活动 |
| 查询活动参与者 | `registration_manager.get_event_participants(event_id)` | 获取活动的所有参与学生 |
| 查询学生报名活动 | `registration_manager.get_student_events(student_id)` | 获取学生报名的所有活动 |

## 数据文件说明

系统使用 JSON 文件持久化存储数据，所有数据文件位于 `data/` 目录下：

### events.json（活动数据）

```json
[
  {
    "id": "abc12345",
    "name": "程序设计竞赛",
    "time": "2026-05-15 14:00:00",
    "location": "教学楼A101",
    "max_participants": 5,
    "current_participants": 3
  }
]
```

| 字段 | 类型 | 说明 |
|------|------|------|
| id | string | 活动唯一标识（8位UUID短ID） |
| name | string | 活动名称 |
| time | string | 活动时间（格式：YYYY-MM-DD HH:MM:SS） |
| location | string | 活动地点 |
| max_participants | int | 人数上限 |
| current_participants | int | 当前已报名人数 |

### students.json（学生数据）

```json
[
  {
    "id": "def67890",
    "name": "张三",
    "student_id": "2023001"
  }
]
```

| 字段 | 类型 | 说明 |
|------|------|------|
| id | string | 系统内部唯一标识 |
| name | string | 学生姓名 |
| student_id | string | 学号（业务唯一标识） |

### registrations.json（报名记录）

```json
[
  {
    "id": "ghi12345",
    "event_id": "abc12345",
    "student_id": "def67890",
    "registered_at": "2026-05-01 10:30:00"
  }
]
```

| 字段 | 类型 | 说明 |
|------|------|------|
| id | string | 报名记录唯一标识 |
| event_id | string | 关联的活动ID |
| student_id | string | 关联的学生ID |
| registered_at | string | 报名时间 |

## 验证方式

### 防重复报名验证

**实现逻辑**（位于 `services/registration_manager.py:20-24`）：

```python
existing_registration = self.storage.get_registration_by_event_and_student(
    event_id, student_id
)
if existing_registration:
    raise ValueError(f"学生 {student.name} 已经报名了活动 {event.name}")
```

**验证方式**：

1. 让同一学生对同一活动报名两次
2. 第一次报名成功
3. 第二次报名会抛出 `ValueError` 异常，提示"学生 X 已经报名了活动 X"

**示例代码**：

```python
import sys
from pathlib import Path
from datetime import datetime

project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from models import Student
from storage import JSONStorage
from services import EventManager, RegistrationManager

storage = JSONStorage()
event_manager = EventManager(storage)
registration_manager = RegistrationManager(storage)

# 创建活动
event = event_manager.create_event(
    name="测试活动",
    time=datetime(2026, 6, 1, 10, 0),
    location="测试地点",
    max_participants=10
)

# 创建学生
student = Student(name="测试学生", student_id="TEST001")
storage.save_student(student)

# 第一次报名 - 成功
registration1 = registration_manager.register(event.id, student.student_id)
print("第一次报名成功")

# 第二次报名 - 应该失败
try:
    registration2 = registration_manager.register(event.id, student.student_id)
    print("错误：重复报名成功了！")
except ValueError as e:
    print(f"防重复报名生效: {e}")
```

### 防超过人数上限验证

**实现逻辑**（位于 `services/registration_manager.py:26-27`）：

```python
if event.is_full():
    raise ValueError(f"活动 {event.name} 已报满")
```

**活动是否已满判断**（位于 `models/event.py:37-38`）：

```python
def is_full(self) -> bool:
    return self.current_participants >= self.max_participants
```

**验证方式**：

1. 创建一个人数上限为 N 的活动
2. 让 N 个不同的学生报名（都成功）
3. 让第 N+1 个学生报名
4. 第 N+1 次报名会抛出 `ValueError` 异常，提示"活动 X 已报满"

**示例代码**：

```python
import sys
from pathlib import Path
from datetime import datetime

project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from models import Student
from storage import JSONStorage
from services import EventManager, RegistrationManager

storage = JSONStorage()
event_manager = EventManager(storage)
registration_manager = RegistrationManager(storage)

# 创建一个人数上限为2的活动
event = event_manager.create_event(
    name="小型活动",
    time=datetime(2026, 6, 1, 10, 0),
    location="小会议室",
    max_participants=2
)

# 创建3个学生
for i in range(3):
    student = Student(name=f"学生{i+1}", student_id=f"STU{i+1:03d}")
    storage.save_student(student)

# 前2个学生报名 - 成功
for i in range(2):
    student_id = f"STU{i+1:03d}"
    registration = registration_manager.register(event.id, student_id)
    student = storage.get_student(student_id)
    print(f"{student.name} 报名成功")

# 检查活动是否已满
event_updated = event_manager.get_event(event.id)
print(f"活动状态: {event_updated.current_participants}/{event_updated.max_participants}")
print(f"活动已满: {event_updated.is_full()}")

# 第3个学生报名 - 应该失败
try:
    registration = registration_manager.register(event.id, "STU003")
    print("错误：超限报名成功了！")
except ValueError as e:
    print(f"防超限报名生效: {e}")
```

### 取消报名验证

**实现逻辑**（位于 `services/registration_manager.py:37-53`）：

```python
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
```

**验证方式**：

1. 让学生报名活动
2. 取消报名
3. 检查活动人数是否减少
4. 检查学生是否不再报名该活动

## 使用示例

```python
import sys
from pathlib import Path
from datetime import datetime

project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from models import Student
from storage import JSONStorage
from services import EventManager, RegistrationManager

# 或者从 main.py 统一导入：
# from main import Student, JSONStorage, EventManager, RegistrationManager

# 初始化存储和管理器
storage = JSONStorage()
event_manager = EventManager(storage)
registration_manager = RegistrationManager(storage)

# 创建活动
event = event_manager.create_event(
    name="技术分享会",
    time=datetime(2026, 6, 1, 14, 0),
    location="会议室A",
    max_participants=20
)

# 创建学生
student = Student(name="小明", student_id="2023001")
storage.save_student(student)

# 报名
try:
    registration = registration_manager.register(event.id, student.student_id)
    print(f"报名成功！报名ID: {registration.id}")
except ValueError as e:
    print(f"报名失败: {e}")

# 检查是否已报名
if registration_manager.is_registered(event.id, student.student_id):
    print("已报名")

# 取消报名
success = registration_manager.cancel_registration(event.id, student.student_id)
if success:
    print("取消报名成功")
```

## 注意事项

1. **数据持久化**：所有操作都会自动保存到 JSON 文件，无需手动保存
2. **人数上限更新**：更新活动人数上限时，新的上限不能小于当前已报名人数
3. **异常处理**：报名相关操作可能抛出 `ValueError`，建议使用 try-except 捕获
4. **学生查询**：可以通过学号或系统内部ID查询学生
5. **导入方式**：可以从 `main.py` 统一导入所有类，也可以分别从 `models`、`services`、`storage` 导入
