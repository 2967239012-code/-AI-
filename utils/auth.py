#通过token查询用户
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, Depends, Header

from config.db_config import get_db
from crud.users import get_user_by_token
async def get_current_user_by_token(authorization:str=Header(...),db:AsyncSession=Depends(get_db)):
    token=authorization.replace("Bearer ","")
    user=await get_user_by_token(token,db)
    if not user:
        raise HTTPException(status_code=401,detail="用户未登录")
    return user