"""工单管理系统主应用入口"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import init_db
from app.routers import router_users, router_tickets, router_comments


# 创建 FastAPI 应用
app = FastAPI(
    title="工单管理系统 API",
    description="一个基于 FastAPI 的简单工单管理系统，支持用户管理、工单 CRUD 和评论功能",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(router_users)
app.include_router(router_tickets)
app.include_router(router_comments)


@app.on_event("startup")
def on_startup():
    """应用启动时初始化数据库"""
    init_db()


@app.get("/")
def root():
    """根路径返回欢迎信息"""
    return {
        "message": "欢迎使用工单管理系统 API",
        "docs": "/docs",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():
    """健康检查端点"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
