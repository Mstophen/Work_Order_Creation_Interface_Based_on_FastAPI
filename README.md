# 工单管理系统 (Ticket Management System)

一个基于 FastAPI 构建的简单工单管理系统，支持用户管理、工单 CRUD 操作和评论功能。

## 功能特性

- **用户管理**: 注册、查询、更新、删除用户
- **工单管理**: 创建、查询、更新、删除工单
- **评论功能**: 为工单添加评论和回复
- **状态管理**: 工单状态流转（待处理 → 处理中 → 已解决 → 已关闭）
- **优先级管理**: 支持低、中、高、紧急四个优先级
- **统计功能**: 工单状态统计摘要

## 技术栈

- **后端框架**: FastAPI
- **Web 服务器**: Uvicorn
- **ORM**: SQLAlchemy
- **数据库**: SQLite (可轻松切换至 MySQL/PostgreSQL)
- **数据验证**: Pydantic
- **密码加密**: hashlib SHA256

## 环境要求

- Python >= 3.14
- uv 包管理器

## 安装步骤

### 1. 确保已安装 uv

```bash
# 如未安装 uv，请先安装
pip install uv
```

### 2. 安装依赖

```bash
# 在项目目录下执行
uv sync
```

### 3. 运行应用

```bash
# 方式一：使用 uvicorn 直接启动
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 方式二：使用 python 运行
python main.py
```

## API 文档

应用启动后，可通过以下地址访问 API 文档：

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API 端点概览

### 用户管理 (`/users`)

| 方法 | 端点 | 描述 |
|------|------|------|
| POST | `/users/` | 创建新用户 |
| GET | `/users/` | 获取用户列表 |
| GET | `/users/{user_id}` | 获取用户详情 |
| PUT | `/users/{user_id}` | 更新用户信息 |
| DELETE | `/users/{user_id}` | 删除用户 |

### 工单管理 (`/tickets`)

| 方法 | 端点 | 描述 |
|------|------|------|
| POST | `/tickets/` | 创建新工单 |
| GET | `/tickets/` | 获取工单列表（支持过滤） |
| GET | `/tickets/{ticket_id}` | 获取工单详情（含评论） |
| PUT | `/tickets/{ticket_id}` | 更新工单信息 |
| DELETE | `/tickets/{ticket_id}` | 删除工单 |
| GET | `/tickets/stats/summary` | 获取工单统计 |

### 评论管理 (`/comments`)

| 方法 | 端点 | 描述 |
|------|------|------|
| POST | `/comments/` | 创建评论 |
| GET | `/comments/ticket/{ticket_id}` | 获取工单的所有评论 |

## 快速开始示例

### 1. 创建用户

```bash
curl -X POST "http://localhost:8000/users/" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "email": "admin@example.com",
    "password": "password123"
  }'
```

### 2. 创建工单

```bash
curl -X POST "http://localhost:8000/tickets/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "系统登录问题",
    "description": "用户无法登录系统，提示密码错误",
    "category": "技术支持",
    "priority": "high"
  }?creator_id=1'
```

### 3. 查看工单统计

```bash
curl "http://localhost:8000/tickets/stats/summary"
```

## 数据模型

### User (用户)
- `id`: 主键
- `username`: 用户名 (唯一)
- `email`: 邮箱 (唯一)
- `password_hash`: 密码哈希 (SHA256)
- `created_at`: 创建时间

### Ticket (工单)
- `id`: 主键
- `title`: 标题
- `description`: 描述
- `status`: 状态 (pending/in_progress/resolved/closed)
- `priority`: 优先级 (low/medium/high/urgent)
- `category`: 分类
- `creator_id`: 创建者 ID
- `assigned_user_id`: 分配给用户 ID
- `created_at`: 创建时间
- `updated_at`: 更新时间
- `resolved_at`: 解决时间

### Comment (评论)
- `id`: 主键
- `content`: 内容
- `ticket_id`: 关联工单 ID
- `author_id`: 作者 ID
- `created_at`: 创建时间

## 项目结构

```
project_01/
├── app/                    # 应用主包
│   ├── __init__.py         # 包初始化
│   ├── main.py             # 应用入口
│   ├── database.py         # 数据库配置
│   ├── models/             # 数据模型
│   │   ├── __init__.py
│   │   ├── user.py         # 用户模型
│   │   ├── ticket.py       # 工单模型
│   │   └── comment.py      # 评论模型
│   ├── schemas/            # Pydantic 模式
│   │   ├── __init__.py
│   │   ├── user.py         # 用户模式
│   │   ├── ticket.py       # 工单模式
│   │   └── comment.py      # 评论模式
│   └── routers/            # API 路由
│       ├── __init__.py
│       ├── users.py        # 用户路由
│       ├── tickets.py      # 工单路由
│       └── comments.py     # 评论路由
├── main.py                 # 入口脚本
├── pyproject.toml          # 项目配置
├── uv.lock                 # 依赖锁文件
├── tickets.db              # SQLite 数据库 (运行时生成)
└── README.md               # 项目文档
```

## 后续迭代计划

1. **认证授权**: 添加 JWT token 认证
2. **邮件通知**: 工单状态变更时发送邮件通知
3. **附件上传**: 支持上传图片、文档等附件
4. **工作流引擎**: 自定义工单流转规则
5. **权限控制**: 基于角色的访问控制 (RBAC)
6. **数据库迁移**: 集成 Alembic 进行数据库版本管理

## License

MIT License
