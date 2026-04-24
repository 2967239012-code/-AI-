from fastapi import Query
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from models.favorite import Favorite
from models.news import News


# 检查用户是否收藏了此新闻
async def check_favorite(userid:int,newsid: int,db:AsyncSession):
    smrt=select(Favorite).where(Favorite.user_id==userid,Favorite.news_id==newsid)
    result=await db.execute(smrt)
    favorite=result.scalar()
    if not favorite:
        return False
    return True

# 添加收藏
async def add_favorite(userid:int,newsid: int,db:AsyncSession):
        result=Favorite(user_id=userid,news_id=newsid)
        db.add(result)
        await db.commit()
        await db.refresh(result)
        return result

# 取消收藏
async def remove_favorite(userid:int,newsid: int,db:AsyncSession):
    smrt=select(Favorite).where(Favorite.user_id==userid,Favorite.news_id==newsid)
    result=await db.execute(smrt)
    favorite=result.scalar()
    if not favorite:
        return False
    await db.delete(favorite)
    await db.commit()
    return True

#获取收藏新闻列表
async def get_favorite_list(db:AsyncSession,userid:int,page:int=1,pagesize:int=Query(10,le=100)):
    smrt=select(News,Favorite.created_at.label("favoriteTime")).join(Favorite,Favorite.news_id==News.id).where(Favorite.user_id==userid).offset((page-1)*pagesize).limit(pagesize).order_by(Favorite.created_at.desc())
    result=await db.execute(smrt)
    news_list = []
    #selsect返回的是元组
    for news, favoriteTime in result.all():
        news.favoriteTime = favoriteTime  # 把时间塞进新闻对象
        news_list.append(news)
    return news_list

#获取收藏新闻列表总数
async def get_favorite_count(db:AsyncSession,userid:int):
    smrt=select(func.count(News.id)).join(Favorite,Favorite.news_id==News.id).where(Favorite.user_id==userid)
    result=await db.execute(smrt)
    count=result.scalar()
    return count

#清空收藏列表
async def clear_favorite(id,db:AsyncSession):
    smrt=select(Favorite).where(Favorite.user_id==id)
    result=await db.execute(smrt)
    favorites=result.scalars().all()
    for favorite in favorites:
        await db.delete(favorite)
    return  True