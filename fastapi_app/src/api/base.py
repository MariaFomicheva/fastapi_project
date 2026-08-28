from fastapi import APIRouter, status, HTTPException, Depends
from schemas.classes import Post
from typing import List
from schemas.classes import User
from domain.user.use_cases.get_user_by_login import GetUserByLoginUseCase
from api.depends import get_get_user_by_login_use_case

router = APIRouter()
posts = []


@router.get("/", status_code=status.HTTP_200_OK, response_model=List[Post])
async def get_posts():
    return posts


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=Post)
async def create_post(post: Post):
    posts.append(post)
    return post


@router.put("/{id}", status_code=status.HTTP_200_OK, response_model=Post)
async def update_post(id: int, updated_post: Post):
    for post in enumerate(posts):
        if id == post[0]:
            posts[post[0]] = updated_post
            return updated_post
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)


@router.delete("/{id}", status_code=status.HTTP_200_OK, response_model=Post)
async def delete_post(id: int):
   for post in enumerate(posts):
       if id == post[0]:
           posts.pop(post[0])
           return {"message": "successfully deleted"}
   raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

@router.get("/user/{username}", status_code=status.HTTP_200_OK, response_model=User)
async def get_user_by_username(
        username: str,
        use_case: GetUserByLoginUseCase = Depends(get_get_user_by_login_use_case)
) -> User:
    user = await use_case.exucute(username=username)
    return user
