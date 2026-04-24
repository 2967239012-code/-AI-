from fastapi import Query
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from models.history import History
from models.news import News


async def add_history(newsId:int, userId:int,db:AsyncSession):
    #先检查用户是否已经浏览过此新闻
    result=select( History).where(History.user_id==userId,History.news_id==newsId)
    history=await db.execute(result)
    history=history.scalar()
    if not history:
        result=History(user_id=userId,news_id=newsId)
        db.add(result)
        await db.commit()
        await db.refresh(result)
        return result
    return history

#获取用户浏览记录
async def get_history_list(db:AsyncSession,userId:int,page:int=1,pagesize:int=Query(10,le=100)):
    result=select(News,History.view_time.label("viewTime")).where(History.user_id==userId,History.news_id==News.id).offset((page-1)*pagesize).limit(pagesize).order_by(History.view_time.desc())
    result=await db.execute(result)
    news_list = []
    for news, viewTime in result.all():
        news.viewTime = viewTime
        news_list.append(news)
    return news_list

#获取用户浏览记录总数
async def get_history_count(db:AsyncSession,userId:int):
    result=select(func.count(History.id)).where(History.user_id==userId)
    result=await db.execute(result)
    count=result.scalar()
    return count

#删除单条浏览记录
async def delete_history(history_id:int, userId:int,db:AsyncSession):
    result=select(History).where(History.news_id==history_id,History.user_id==userId)
    history1=await db.execute(result)
    history=history1.scalar()
    if not history:
        return False
    await db.delete(history)
    await db.commit()
    return True

#清空浏览记录
async def clear_history(userId:int,db:AsyncSession):
    result=select(History).where(History.user_id==userId)
    history=await db.execute(result)
    history=history.scalars().all()
    for history1 in history:
        await db.delete(history1)
    return True
