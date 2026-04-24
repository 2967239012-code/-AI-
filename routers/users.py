import re

from pip._internal import utils

from models.users import User
from utils.auth import get_current_user_by_token
from utils.response import successResponse
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_config import get_db
from crud import users
from schemas.users import UserRequest, UserInfo, UserResponse, UpdateUserInfo, UpdatePassword
from utils.secirty import  verify_password

router=APIRouter(prefix="/api/user",tags=["users"])
@router.post("/register")
async def register(user_data:UserRequest,db:AsyncSession=Depends(get_db)):
    user=await users.get_user_by_username(user_data.username,db)
    if user:
        raise HTTPException(status_code=400,detail="用户名已存在")
    user=await users.create_user(user_data,db)
    token=await users.create_token(user.id,db)
    # return {"code":200,
    #         "message":"注册成功",
    #         "data":{
    #             "token":token,
    #             "userInfo":{
    #                 "id":user.id,
    #                 "username":user.username,
    #                 "bio":user.bio,
    #                 "avatar":user.avatar
    #             }
    #         }
    #     }
    response_data=UserResponse(token=token,userInfo=UserInfo.model_validate(user))
    return successResponse(message="注册成功",data=response_data)

@router.post("/login")
async def login(user_data:UserRequest,db:AsyncSession=Depends(get_db)):
    user=await users.get_user_by_username(user_data.username,db)
    if not user:
        raise HTTPException(status_code=400,detail="用户名不存在")
    if verify_password(user_data.password,user.password):
        token=await users.create_token(user.id,db)
        response_data=UserResponse(token=token,userInfo=UserInfo.model_validate(user))
        return successResponse(message="登录成功",data=response_data)
    raise HTTPException(status_code=400,detail="用户名或密码错误")

@router.get("/info")
async def info(user:User=Depends(get_current_user_by_token)):
    return successResponse(message="获取用户信息成功",data=UserInfo.model_validate(user))

#修改用户信息
@router.put("/update")
async def update_user_info(user_info:UpdateUserInfo,user:User=Depends(get_current_user_by_token),db:AsyncSession=Depends(get_db)):
    user=await users.update_user_info(user.id,user_info,db)
    return successResponse(message="修改用户信息成功",data=UserInfo.model_validate(user))

#修改密码
@router.put("/password")
async def update_password(password_data:UpdatePassword,user:User=Depends(get_current_user_by_token),db:AsyncSession=Depends(get_db)):
    user=await users.update_password(password_data.oldPassword,password_data.newPassword,user,db)
    if not user:
        raise HTTPException(status_code=400,detail="修改密码失败")
    return successResponse(message="修改密码成功")