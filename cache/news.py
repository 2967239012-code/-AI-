import json

from config.cache_conf import set_cache
from config.cache_conf import get_string
CATEGORY_KEY="news:category"
NEWSLIST_KEY="news:list"
NEWSDETAIL_KEY="news:detail"
NEWSTUIJIAN_KEY="news:tuijian"
#获取新闻分类缓存
async def get_category_cache():
    return await get_string(CATEGORY_KEY)
#设置新闻分类缓存
async def set_category_cache(data,expire=7200):
    return await set_cache(CATEGORY_KEY,data,expire)



#设置新闻列表缓存
async def set_newslist_cache(categooy_id:int,page:int,pagesize:int,data,expire=7200):
    #把categooy_id:int,page:int,pagesize:int转为字符串
    str=f"{NEWSLIST_KEY}:{categooy_id}:{page}:{pagesize}"
    return await set_cache(str,data,expire)

#获取新闻列表缓存
async def get_newslist_cache(categooy_id:int,page:int,pagesize:int):
    str=f"{NEWSLIST_KEY}:{categooy_id}:{page}:{pagesize}"
    return await get_string(str)

#查询新闻详情缓存
async def get_newsdetail_cache(news_id:int):
    return await get_string(f"{NEWSDETAIL_KEY}:{news_id}")
#设置新闻详情缓存
async def set_newsdetail_cache(news_id:int,data,expire=7200):
    return await set_cache(f"{NEWSDETAIL_KEY}:{news_id}",data,expire)

#查询推荐新闻缓存
async def get_tuijian_cache(category_id:int,news_id:int):
    return await get_string(f"{NEWSTUIJIAN_KEY}:{category_id}:{news_id}")
#设置推荐新闻缓存
async def set_tuijian_cache(category_id:int,news_id:int,data,expire=7200):
    return await set_cache(f"{NEWSTUIJIAN_KEY}:{category_id}:{news_id}",data,expire)