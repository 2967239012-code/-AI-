#创建API实例

from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_config import get_db
from crud import news

router=APIRouter(prefix="/api/news",tags=["news"])
@router.get("/categories")
async def get_categories(skip:int=0,limit:int=100,db:AsyncSession=Depends(get_db)):
    result= await news.get_categories(db,skip,limit)
    return {
        "code":200,
        "message":"success",
        "data":result
    }
@router.get("/list")
async def get_news_list(categoryId:int,page:int=1,pagesize:int=Query(10,le=100),db:AsyncSession=Depends(get_db)):
    result= await news.get_news_list(db,categoryId, page,pagesize)
    total= await news.get_news_count(db,categoryId)
    #判断是否还有没有更多,如果页数乘以数量小于总数，则还有更多，返回True
    count=page*pagesize<total
    return {
        "code":200,
        "message":"success",
        "data": {
            "list":result,
            "total":total,
            "hasMore":count
        }
    }

#GET /api/news/detail?id=1
@router.get("/detail")
async def get_news_detail(id:int,db:AsyncSession=Depends(get_db)):
    result= await news.get_news_detail(db,id)
    if not result:
        raise HTTPException(status_code=404,detail="新闻不存在")
    #让新闻浏览量+1
    result2=await news.update_news_view_count(db,id)
    if not result2:
        raise HTTPException(status_code=404,detail="新闻不存在")
    #获取相关推荐新闻
    result3=await news.get_tuijian(db,result.category_id,id)
    return {
        "code":200,
        "message":"success",
        "data":{
            "id":result.id,
            "title":result.title,
            "content":result.content,
            "image":result.image,
            "author":result.author,
            "category_id":result.category_id,
            "publishTime":result.publish_time,
            "views":result.views,
            "relatedNews":result3
        }
    }
