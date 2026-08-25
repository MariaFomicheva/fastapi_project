from pydantic import BaseModel, SecretStr, Field


class User(BaseModel):
    login: str
    password: SecretStr

class Post(BaseModel):
    author: User
    text: str = Field(max_length=10)
