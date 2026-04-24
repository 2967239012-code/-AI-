import traceback
from fastapi import Request, HTTPException  # 这里修复
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from starlette import status
from starlette.responses import JSONResponse

DEBUG_MODE = True

# 1. HTTP 业务异常处理
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "code": exc.status_code,
            "message": exc.detail,
            "data": None
        }
    )

# 2. 数据库唯一键/外键异常
async def integrity_exception_handler(request: Request, exc: IntegrityError):
    error_msg = str(exc.orig)

    if "username_UNIQUE" in error_msg or "Duplicate entry" in error_msg:
        detail = "用户名已存在"
    elif "FOREIGN KEY" in error_msg:
        detail = "关联数据不存在"
    else:
        detail = "数据约束冲突，请检查输入"

    error_data = None
    if DEBUG_MODE:
        error_data = {
            "error_type": "IntegrityError",
            "error_detail": error_msg,
            "path": str(request.url)
        }

    return JSONResponse(
        # ✅ 修复
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "code": 400,
            "message": detail,
            "data": error_data
        }
    )

# 3. SQLAlchemy 数据库异常
async def sqlalchemy_exception_handler(request: Request, exc: SQLAlchemyError):
    error_data = None
    if DEBUG_MODE:
        error_data = {
            "error_type": str(type(exc)),  # ✅ 修复
            "error_detail": str(exc),
            "traceback": traceback.format_exc(),
            "path": str(request.url)
        }

    return JSONResponse(
        # ✅ 修复
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "code": 500,
            "message": "数据库操作失败",
            "data": error_data
        }
    )

# 4. 全局通用异常
async def general_exception_handler(request: Request, exc: Exception):
    error_data = None
    if DEBUG_MODE:
        error_data = {
            "error_type": str(type(exc)),  # ✅ 修复
            "error_detail": str(exc),
            "traceback": traceback.format_exc(),
            "path": str(request.url)
        }

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "code": 500,
            "message": "服务器内部错误",
            "data": error_data
        }
    )