from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_config import get_db
from crud import favorite
from models.users import User
from schemas.favorite import FavoriteRequest, Favoriteselect, FavoriteResponse
from utils.auth import get_current_user_by_token
from utils.response import successResponse

router=APIRouter(prefix="/api/favorite",tags=["favorite"])
#检查新闻收藏状态
@router.get("/check")
async def check_favorite(newsId: int, user: User=Depends(get_current_user_by_token),db:AsyncSession=Depends(get_db)):
    result=await favorite.check_favorite(user.id,newsId,db)
    return successResponse(message="获取收藏状态成功",data=Favoriteselect(isFavorite= result))

#添加收藏
@router.post("/add")
async def add_favorite(data:FavoriteRequest, user: User=Depends(get_current_user_by_token),db:AsyncSession=Depends(get_db)):
    result=await favorite.add_favorite(user.id,data.newsId,db)
    return successResponse(message="添加收藏成功",data=result)

#取消收藏
@router.delete("/remove")
async def remove_favorite(newsId:int, user: User=Depends(get_current_user_by_token),db:AsyncSession=Depends(get_db)):
    result=await favorite.remove_favorite(user.id,newsId,db)
    if result:
        return successResponse(message="取消收藏成功")
    else:
        return successResponse(message="取消收藏失败")

#获取新闻列表
@router.get("/list")
async def get_favorite_list(page:int=1,pagesize:int=Query(10,le=100), user: User=Depends(get_current_user_by_token),db:AsyncSession=Depends(get_db)):
    result=await favorite.get_favorite_list(db,user.id,page,pagesize)
    total=await favorite.get_favorite_count(db,user.id)
    hasMore=page*pagesize<total
    daat=FavoriteResponse(total=total,list=result,hasMore=hasMore)
    return successResponse(message="获取收藏列表成功",data=daat)

#清空收藏列表
@router.delete("/clear")
async def clear_favorite( user: User=Depends(get_current_user_by_token),db:AsyncSession=Depends(get_db)):
    result=await favorite.clear_favorite(user.id,db)
    if result:
        return successResponse(message="清空收藏列表成功")
    else:
        return successResponse(message="清空收藏列表失败")