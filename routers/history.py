from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_config import get_db
from crud import history
from models.users import User
from schemas.history import Historyrequest, histoyrlist
from utils.auth import get_current_user_by_token
from utils.response import successResponse

router=APIRouter(prefix="/api/history",tags=["history"])
#添加浏览记录
@router.post("/add")
async def add_history(newsId:Historyrequest, user: User=Depends(get_current_user_by_token),db:AsyncSession=Depends(get_db)):
    result=await history.add_history(newsId.newsId,user.id,db)
    return successResponse(message="添加浏览记录成功",data=result)

#获取浏览历史列表
@router.get("/list")
async def get_history_list(page:int=1,pagesize:int=Query(10,le=100), user: User=Depends(get_current_user_by_token),db:AsyncSession=Depends(get_db)):
    result=await history.get_history_list(db,user.id,page,pagesize)
    total=await history.get_history_count(db,user.id)
    hasMore=page*pagesize<total
    data=histoyrlist(list=result,total=total,hasMore=hasMore)
    return successResponse(message="获取浏览历史列表成功",data=data)

#删除单条历史记录
@router.delete("/delete/{history_id}")
async def delete_history(history_id: int, user: User=Depends(get_current_user_by_token),db:AsyncSession=Depends(get_db)):
    result=await history.delete_history(history_id,user.id,db)
    if result:
        return successResponse(message="删除成功")
    else:
        return successResponse(message="删除失败")

#清空历史记录
@router.delete("/clear")
async def clear_history(user: User=Depends(get_current_user_by_token),db:AsyncSession=Depends(get_db)):
    result=await history.clear_history(user.id,db)
    if result:
        return successResponse(message="清空成功")
    else:
        return successResponse(message="清空失败")
