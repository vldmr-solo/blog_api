from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    email: str


class PostCreate(BaseModel):
    title: str
    content: str
    author_id: int


class PostUpdate(BaseModel):
    title: str
    content: str