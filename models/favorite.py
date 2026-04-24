from datetime import datetime

from sqlalchemy import Index, Integer, ForeignKey, DateTime, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped

from models.news import News
from models.users import User


class Base(DeclarativeBase):
     pass

class Favorite(Base):
    __tablename__ = "favorite"
    # 创建索引，提升查询速度
    __table_args__ = (
        UniqueConstraint("user_id","news_id"),
        Index("fk_favorite_user_id_idx","user_id"),
        Index("fk_favorite_news_id_idx","news_id"),
    )
    id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True,comment="收藏id")
    user_id:Mapped[int]=mapped_column(Integer,ForeignKey(User.id),nullable=False,comment="用户id")
    news_id:Mapped[int]=mapped_column(Integer,ForeignKey(News.id),nullable=False,comment="新闻id")
    created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.now(),comment="创建时间")
    def __repr__(self):
        return f"<Favorite(id={self.id},user_id={self.user_id},news_id={self.news_id},created_at={self.created_at})>"