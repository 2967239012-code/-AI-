import json

from fastapi.encoders import jsonable_encoder
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from cache.news import get_category_cache, set_category_cache, get_newslist_cache, set_newslist_cache, \
    get_newsdetail_cache, set_newsdetail_cache, get_tuijian_cache, set_tuijian_cache
from models.news import Category, News


async def get_categories(db:AsyncSession,skip:int=0,limit:int=100):
    value=await get_category_cache()
    if value:
        value=json.loads(value)
        #直接给前端的是字典或者字典列表【{}，{}】格式，不加这个就是字符串的字典格式‘【{}，{}】‘
        return value
    srmt=select(Category).offset(skip).limit(limit)
    result=await db.execute(srmt)
    categories=result.scalars().all()#ORM
    if categories:
        await set_category_cache(jsonable_encoder(categories))
    return categories

async def get_news_list(db:AsyncSession,categoryId,page,pagesize):
    #先从redis中获取
    value=await get_newslist_cache(categoryId,page,pagesize)
    if value:
        value=json.loads(value)
        return value
    srmt=select(News).where(News.category_id==categoryId).offset((page-1)*pagesize).limit(pagesize)
    result=await db.execute(srmt)
    news=result.scalars().all()
    if news:
        await set_newslist_cache(categoryId,page,pagesize,jsonable_encoder(news))
    return news

#查询指定分类下新闻的数量
async def get_news_count(db:AsyncSession,categoryId):
    srmt=select(func.count(News.id)).where(News.category_id==categoryId)
    result=await db.execute(srmt)
    count=result.scalar()
    return count

async def get_news_detail(db:AsyncSession,newsId):
    value=await get_newsdetail_cache(newsId)
    if value:
        value=json.loads(value)
        #单条新闻对象，是对象，可以用a.id 获取属性
        return News(**value)
    srmt=select(News).where(News.id==newsId)
    result=await db.execute(srmt)
    news=result.scalar()
    if news:
        # ✅ 正确：必须存 jsonable_encoder 之后的字典
        await set_newsdetail_cache(newsId, jsonable_encoder(news))
    return news

async def update_news_view_count(db:AsyncSession,newsId):
    #让这个新闻浏览量+1
    srmt=select(News).where(News.id==newsId)
    result=await db.execute(srmt)
    news=result.scalar()
    news.views+=1
    await db.commit()
    return news

async def get_tuijian(db:AsyncSession,categoryId,id):
    value=await get_tuijian_cache(categoryId,id)
    if value:
        #多条新闻对象
        value=json.loads(value)
        return value
    srmt=select(News).where(News.category_id==categoryId,News.id!=id).order_by(News.views.desc(),News.publish_time.desc()).limit(5)
    result=await db.execute(srmt)
    news=result.scalars().all()
    if news:
        await set_tuijian_cache(categoryId, id, jsonable_encoder(news))
    return [{"id":result.id,
            "title":result.title,
            "content":result.content,
            "image":result.image,
            "author":result.author,
            "category_id":result.category_id,
            "publishTime":result.publish_time,
            "views":result.views}for result in news ]
