from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..models import User, Post, Comment

async def get_user(db: AsyncSession):
    user_result = await db.execute(select(User))
    return user_result.scalars().all()

async def get_post(db: AsyncSession):
    post_result = await db.execute(select(Post))
    return post_result.scalars().all()

async def get_comment(db: AsyncSession):
    comment_result = await db.execute(select(Comment))
    return comment_result.scalars().all()


