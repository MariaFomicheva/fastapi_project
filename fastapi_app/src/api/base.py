from fastapi import APIRouter, status, HTTPException, Depends
from schemas.classes import User as UserSchema, Category as CategorySchema, Post as PostSchema
from schemas.classes import Location as LocationSchema, Comment as CommentSchema
from infrastructure.sqlite.models import *
from typing import List
from domain.user.use_cases.get_user_by_login import GetUserByLoginUseCase
from domain.post.use_cases.get_post import GetPostUseCase
from domain.category.use_cases.get_category import GetCategoryUseCase
from domain.location.use_cases.get_location import GetLocationUseCase
from domain.comment.use_cases.get_comment import GetCommentUseCase
from domain.location.use_cases.post_location import PostLocationUseCase
from domain.comment.use_cases.post_comment import PostCommentUseCase
from domain.category.use_cases.post_category import PostCategoryUseCase
from domain.post.use_cases.post_post import PostPostUseCase
from domain.user.use_cases.post_user import PostUserUseCase
from api.depends import get_get_user_by_login_use_case
from api.depends import get_get_post_use_case
from api.depends import get_get_category_use_case
from api.depends import get_get_comment_use_case
from api.depends import get_get_location_use_case
from api.depends import post_post_post_use_case
from api.depends import post_post_comment_use_case
from api.depends import post_post_location_use_case
from api.depends import post_post_user_use_case
from api.depends import post_post_category_use_case

router = APIRouter()
#
# @router.put("/{id}", status_code=status.HTTP_200_OK, response_model=Post)
# async def update_post(id: int, updated_post: Post):
#     for post in enumerate(posts):
#         if id == post[0]:
#             posts[post[0]] = updated_post
#             return updated_post
#     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
#
#
# @router.delete("/{id}", status_code=status.HTTP_200_OK, response_model=Post)
# async def delete_post(id: int):
#    for post in enumerate(posts):
#        if id == post[0]:
#            posts.pop(post[0])
#            return {"message": "successfully deleted"}
#    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

@router.get("/user/{username}", status_code=status.HTTP_200_OK, response_model=UserSchema)
async def get_user_by_username(
        username: str,
        use_case: GetUserByLoginUseCase = Depends(get_get_user_by_login_use_case)
) -> User:
    user = await use_case.execute(username=username)
    return user

@router.get("/category/{name}", status_code=status.HTTP_200_OK, response_model=CategorySchema)
async def get_category(
        name: str,
        use_case: GetCategoryUseCase = Depends(get_get_category_use_case)
) -> Category:
    category = await use_case.execute(name=name)
    return category

@router.get("/post/{id}", status_code=status.HTTP_200_OK, response_model=PostSchema)
async def get_post(
        post_id: int,
        use_case: GetPostUseCase = Depends(get_get_post_use_case)
) -> Post:
    post = await use_case.execute(post_id=post_id)
    return post

@router.get("/location/{name}", status_code=status.HTTP_200_OK, response_model=LocationSchema)
async def get_location(
        name: str,
        use_case: GetLocationUseCase = Depends(get_get_location_use_case)
) -> Location:
    location = await use_case.execute(name=name)
    return location

@router.get("/comment/{comment_id}", status_code=status.HTTP_200_OK, response_model=CommentSchema)
async def get_comment(
        comment_id: int,
        use_case: GetCommentUseCase = Depends(get_get_comment_use_case)
) -> Comment:
    comment = await use_case.execute(comment_id=comment_id)
    return comment


@router.post("/user", status_code=status.HTTP_200_OK, response_model=UserSchema)
async def create_user(
        new_user: UserSchema,
        use_case: PostUserUseCase = Depends(post_post_user_use_case)
) -> User:
    user = await use_case.execute(new_user=new_user)
    return user

@router.post("/post", status_code=status.HTTP_200_OK, response_model=PostSchema)
async def create_post(
        new_post: PostSchema,
        use_case: PostPostUseCase = Depends(post_post_post_use_case)
) -> Post:
    post = await use_case.execute(new_post=new_post)
    return post

@router.post("/location", status_code=status.HTTP_200_OK, response_model=LocationSchema)
async def create_location(
        new_location: LocationSchema,
        use_case: PostLocationUseCase = Depends(post_post_location_use_case)
) -> Location:
    location = await use_case.execute(new_location=new_location)
    return location

@router.post("/category", status_code=status.HTTP_200_OK, response_model=CategorySchema)
async def create_category(
        new_category: CategorySchema,
        use_case: PostCategoryUseCase = Depends(post_post_category_use_case)
) -> Category:
    category = await use_case.execute(new_category=new_category)
    return category

@router.post("/comment", status_code=status.HTTP_200_OK, response_model=CommentSchema)
async def create_comment(
        new_comment: CommentSchema,
        use_case: PostCommentUseCase = Depends(post_post_comment_use_case)
) -> Comment:
    comment = await use_case.execute(new_comment=new_comment)
    return comment