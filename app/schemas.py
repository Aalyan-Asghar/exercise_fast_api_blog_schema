from pydantic import BaseModel, EmailStr

class CreateUser(BaseModel):
    name: str
    email: EmailStr

class ReadUser(BaseModel):
    id: int
    name: str
    email: EmailStr

    model_config = {
        "from_attributes": True
    }

class CreatePost(BaseModel):
    user_id: int
    post_body: str

class ReadPost(BaseModel):
    id: int
    user_id: int
    post_body: str

    model_config = {
        "from_attributes": True
    }

class CreateComment(BaseModel):
    user_id: int
    post_id: int
    comment_body: str

class ReadComment(BaseModel):
    id: int
    user_id: int
    post_id: int
    comment_body: str

    model_config = {
        "from_attributes": True
    }