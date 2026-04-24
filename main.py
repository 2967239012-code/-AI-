from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from routers import news, users, favorite, history
from utils.register_exception import register_exception

app = FastAPI()
register_exception( app)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {"message": "Hello World"}

#挂载路由
app.include_router(news.router)
app.include_router(users.router)
app.include_router(favorite.router)
app.include_router(history.router)
