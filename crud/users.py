#根据用户名查询数据库

import uuid
from datetime import datetime, timedelta

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.users import User, user_token
from schemas.users import UserRequest, UpdateUserInfo
from utils.secirty import hashpassword, verify_password


async def get_user_by_username(username:str,db:AsyncSession):
    srmt=select(User).where(User.username==username)
    result=await db.execute(srmt)
    return result.scalar_one_or_none()

#创建用户
async def create_user(user_data:UserRequest,db:AsyncSession):
     #对密码加密
        userpassword=hashpassword(user_data.password)
        user=User(username=user_data.username,password=userpassword)
        db.add(user)
        await db.commit()
        await db.refresh(user)
        return user




#生成Token
async def create_token(user_id:int,db:AsyncSession):

        token=str(uuid.uuid4())
        #设置过期时间
        expires_at =datetime.now() + timedelta(days=7)
        #查询user_token表中的用户是否有token，有就更新，没有就添加
        srmt=select(user_token).where(user_token.user_id==user_id)
        result=await db.execute(srmt)
        result=result.scalar_one_or_none()
        if result:
            result.token=token
            result.expires_at=expires_at
        else:
            result=user_token(user_id=user_id,token=token,expires_at=expires_at)
            db.add(result)
        await db.commit()
        return  token

#根据token查询是否有token或者判断token是否过期
async def get_user_by_token(token:str,db:AsyncSession):
    srmt=select(user_token).where(user_token.token==token)
    result=await db.execute(srmt)
    result=result.scalar_one_or_none()
    if not result or result.expires_at < datetime.now():
        raise HTTPException(status_code=401,detail="请重新登录")
    #查询用户
    srmt=select(User).where(User.id==result.user_id)
    result=await db.execute(srmt)
    return result.scalar_one_or_none()

#更新用户信息
async def update_user_info(id:int,user_data:UpdateUserInfo,db:AsyncSession):
    srmt=select(User).where(User.id==id)
    result=await db.execute(srmt)
    user=result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404,detail="用户不存在")
    #没有设置值的不更新
    if user_data.nickname is not None:
        user.nickname=user_data.nickname
    if user_data.avatar is not None:
        user.avatar=user_data.avatar
    if user_data.gender is not None:
        user.gender=user_data.gender
    if user_data.bio is not None:
        user.bio=user_data.bio
    if user_data.phone is not None:
        user.phone=user_data.phone
    await db.commit()
    #获取更新后的用户信息
    srmt=await get_user_by_username(user.username,db)
    return srmt

#修改密码
async def update_password(oldpassword:str,uapdatepassword:str,user:User,db:AsyncSession):
    #验证旧密码
    if not verify_password(oldpassword,user.password):
        return False
    newpasswprd=hashpassword(uapdatepassword)
    user.password=newpasswprd
    #更加保险，规避session过期
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return True

