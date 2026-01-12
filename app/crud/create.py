from sqlalchemy.ext.asyncio import AsyncSession
from ..models import User, Post, Comment
from ..schemas import CreateUser, CreatePost, CreateComment

async def create_user(db: AsyncSession, user: CreateUser):
    db_user = User(name = user.name, email = user.email)
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user

async def create_post(db: AsyncSession, post: CreatePost):
    user = await db.get(User, post.user_id)
    if not user:
        raise ValueError(f"User with id {post.user_id} does not exist")

    db_post = Post(user_id = post.user_id, post_body = post.post_body)
    db.add(db_post)
    await db.commit()
    await db.refresh(db_post)
    return db_post

async def create_comment(db: AsyncSession, comment: CreateComment):
    user = await db.get(User, comment.user_id)
    if not user:
        raise ValueError(f"User with id {comment.user_id} does not exist")

    post = await db.get(Post, comment.post_id)
    if not post:
        raise ValueError(f"Post with id {comment.post_id} does not exist")

    db_comment = Comment(user_id = comment.user_id, post_id = comment.post_id, comment_body = comment.comment_body)
    db.add(db_comment)
    await db.commit()
    await db.refresh(db_comment)
    return db_comment