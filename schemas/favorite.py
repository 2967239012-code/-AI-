from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class Favoriteselect(BaseModel):
    isFavorite: bool

class FavoriteRequest(BaseModel):
    newsId: int

class Newslist(BaseModel):
    id: int
    title: str
    description: str
    content: str
    image: str
    author: str
    category_id: int
    publish_time: datetime=Field(alias="publishTime")
    views: int
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)


class shoucang(Newslist):
    #created_at对应favoriteTime
    favoriteTime: datetime
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

class FavoriteResponse(BaseModel):
    total: int
    list: list[shoucang]
    hasMore: bool
    model_config = ConfigDict(from_attributes=True)
