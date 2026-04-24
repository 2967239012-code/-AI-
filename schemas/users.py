from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class UserRequest(BaseModel):
    username:str
    password:str

class UserInfoBase(BaseModel):
    nickname:Optional[str]
    avatar:Optional[str]
    gender:Optional[str]
    bio:Optional[str]
class UserInfo(UserInfoBase):
    id: int
    username: str
    model_config = ConfigDict(from_attributes=True)

class UserResponse(BaseModel):
    token:str
    user_info:UserInfo=Field(...,alias="userInfo")
    #模型配置
    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True
    )

#更新用户信息
class UpdateUserInfo(BaseModel):
    nickname:Optional[str]=None
    avatar:Optional[str]= None
    gender:Optional[str]= None
    bio:Optional[str]= None
    phone:Optional[str]= None

#修改密码
class UpdatePassword(BaseModel):
    oldPassword:str
    newPassword: str