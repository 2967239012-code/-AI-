#创建redis连接对象
import json
from typing import Any

from redis.asyncio import Redis
redis=Redis(host="127.0.0.1",port=6379,db=0,decode_responses=True)

#读取字符串
async def get_string(key:str):
    try:
        value=await redis.get(key)
        return value
    except Exception as e:
        print(e)
        return None

#读取列表或字典
async def get_list_or_dict(key:str):
    try:
        value=await redis.get(key)
        if value:
            return json.loads(value)
        return None
    except Exception as e:
        print(e)
        return None

#设置缓存
async def set_cache(key:str,value:Any,expire:int=3600):
    try:
        if isinstance(value,dict) or isinstance(value,list):
            value=json.dumps(value)
        await redis.set(key,value,expire)
        return True
    except Exception as e:
        print(e)
        return False



