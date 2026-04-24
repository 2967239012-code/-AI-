from datetime import datetime

from sqlalchemy import Index, Integer, DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Bass(DeclarativeBase):
    pass

class History(Bass):
    __tablename__ = "history"
    __table_args__ = (
        Index("fk_history_user_id_idx", "user_id"),
        Index("fk_history_news_id_idx", "news_id"),
    )
    id :Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, comment="浏览记录id")
    user_id :Mapped[int] = mapped_column(Integer, nullable=False, comment="用户id")
    news_id :Mapped[int] = mapped_column(Integer, nullable=False, comment="新闻id")
    view_time:Mapped[datetime]=mapped_column(DateTime,default=datetime.now(),comment="浏览时间")
    def __repr__(self):
        return f"<History(id={self.id},user_id={self.user_id},news_id={self.news_id},view_time={self.view_time})>"