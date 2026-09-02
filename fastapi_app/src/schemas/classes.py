from pydantic import BaseModel, SecretStr, Field, ConfigDict
from datetime import datetime

from pydantic.v1 import EmailStr

class Location(BaseModel):
    name: str
    is_published: bool
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class Category(BaseModel):
    name: str
    description: str
    created_at: datetime
    is_published: bool
    model_config = ConfigDict(from_attributes=True)

class User(BaseModel):
    username: str
    password: str
    first_name: str
    last_name: str
    email: str
    model_config = ConfigDict(from_attributes=True)

class Post(BaseModel):
    author: User
    title: str = Field(max_length=10)
    id: int
    created_at: datetime
    text: str
    location: Location
    category: Category
    image: None
    pub_date: datetime
    is_published: bool
    model_config = ConfigDict(from_attributes=True)

class Comment(BaseModel):
    author: User
    text: str
    created_at: datetime
    id: int
    post: Post
    model_config = ConfigDict(from_attributes=True)


