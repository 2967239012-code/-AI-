from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

DATABASE_URL="mysql+aiomysql://root:123456@localhost:3306/news_app?charset=utf8mb4"
#创建异步引擎
engine=create_async_engine(DATABASE_URL,
                           echo=True,
                           pool_size=10,
                           max_overflow=20)
#创建异步会话工厂
SessionLocal=async_sessionmaker(bind=engine,class_=AsyncSession,expire_on_commit=False)
#依赖项，用于获取数据库会话
async def get_db():
     async with SessionLocal() as session:
        try:
            yield session
            await session.commit()
        except:
            await session.rollback()
            raise
        finally:
            await session.close()
