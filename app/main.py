from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from .database import engine, Base, get_db
from .schemas import CreateUser, ReadUser, CreatePost, ReadPost, CreateComment, ReadComment
from .crud import read, create

app = FastAPI()

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.post("/users", response_model=ReadUser)
async def create_user_api(user: CreateUser, db: AsyncSession = Depends(get_db)):
    return await create.create_user(db, user)

@app.get("/users", response_model=list[ReadUser])
async def read_user(db: AsyncSession = Depends(get_db)):
    return await read.get_user(db)

@app.post("/posts", response_model=ReadPost)
async def create_post_api(post: CreatePost, db: AsyncSession = Depends(get_db)):
    return await create.create_post(db, post)

@app.get("/posts", response_model=list[ReadPost])
async def read_post(db: AsyncSession = Depends(get_db)):
    return await read.get_post(db)

@app.post("/comments", response_model=ReadComment)
async def create_comment_api(comment: CreateComment, db: AsyncSession = Depends(get_db)):
    return await create.create_comment(db, comment)

@app.get("/comments", response_model=list[ReadComment])
async def read_comment(db: AsyncSession = Depends(get_db)):
    return await read.get_comment(db)
