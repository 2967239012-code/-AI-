from datetime import datetime
from typing import Optional

from sqlalchemy import Integer, Index, String, Enum, DateTime, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "user"
    # 创建索引，提升查询速度
    __table_args__ = (
        Index("fk_user_username_idx","username"),
        Index("fk_user_phone_idx","phone"),
    )
    id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True,comment="用户id")
    username:Mapped[str]=mapped_column(String(50),unique=True,nullable=False,comment="用户名")
    password:Mapped[str]=mapped_column(String(50),nullable=False,comment="密码")
    nickname:Mapped[Optional[ str]]=mapped_column(String(50),comment="昵称")
    avatar:Mapped[Optional[ str]]=mapped_column(String(255),comment="头像")
    gender:Mapped[Optional[str]]=mapped_column(Enum("male","female","unknown"),comment="性别")
    bio:Mapped[Optional[ str]]=mapped_column(String(255),comment="简介")
    phone:Mapped[Optional[ str]]=mapped_column(String(50),unique=True,comment="手机号")
    created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.now(),comment="创建时间")
    updated_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.now(),comment="更新时间")
    def __repr__(self):
        return f"<User(id={self.id},username={self.username},password={self.password},nickname={self.nickname},avatar={self.avatar},gender={self.gender},bio={self.bio},phone={self.phone},created_at={self.created_at},updated_at={self.updated_at})>"

class user_token(Base):
    __tablename__ = "user_token"
    # 创建索引，提升查询速度
    __table_args__ = (
        Index("fk_user_token_user_id_idx","user_id"),
        Index("fk_user_token_token_idx","token"),
    )
    id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True,comment="用户id")
    #登录的时候user表加载了，所以可以用字符串匹配表加载
    user_id:Mapped[int]=mapped_column(Integer,ForeignKey("user.id"),nullable=False,comment="用户id")
    token:Mapped[str]=mapped_column(String(255),nullable=False,comment="token")
    expires_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.now(),comment="过期时间")
    created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.now(),comment="创建时间")
    def __repr__(self):
        return f"<user_token(id={self.id},user_id={self.user_id},token={self.token},expires_at={self.expires_at},created_at={self.created_at})>"