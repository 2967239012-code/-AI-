from datetime import datetime

from pydantic import BaseModel, ConfigDict

from schemas.favorite import Newslist


class Historyrequest(BaseModel):
    newsId: int

class liulan(Newslist):
    viewTime: datetime
    model_config = ConfigDict(from_attributes=True,populate_by_name=True)

class histoyrlist(BaseModel):
    list:list [liulan]
    total: int
    hasMore: bool
    model_config = ConfigDict(from_attributes=True,populate_by_name=True)