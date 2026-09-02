from domain.user.use_cases.get_user_by_login import GetUserByLoginUseCase
from domain.location.use_cases.get_location import GetLocationUseCase
from domain.category.use_cases.get_category import GetCategoryUseCase
from domain.comment.use_cases.get_comment import GetCommentUseCase
from domain.post.use_cases.get_post import GetPostUseCase
from domain.user.use_cases.post_user import PostUserUseCase
from domain.location.use_cases.post_location import PostLocationUseCase
from domain.category.use_cases.post_category import PostCategoryUseCase
from domain.comment.use_cases.post_comment import PostCommentUseCase
from domain.post.use_cases.post_post import PostPostUseCase



def get_get_user_by_login_use_case() -> GetUserByLoginUseCase:
    return GetUserByLoginUseCase()
def get_get_location_use_case() -> GetLocationUseCase:
    return GetLocationUseCase()
def get_get_category_use_case() -> GetCategoryUseCase:
    return GetCategoryUseCase()
def get_get_comment_use_case() -> GetCommentUseCase:
    return GetCommentUseCase()
def get_get_post_use_case() -> GetPostUseCase:
    return GetPostUseCase()
def post_post_post_use_case() -> PostPostUseCase:
    return PostPostUseCase()
def post_post_category_use_case() -> PostCategoryUseCase:
    return PostCategoryUseCase()
def post_post_comment_use_case() -> PostCommentUseCase:
    return PostCommentUseCase()
def post_post_location_use_case() -> PostLocationUseCase:
    return PostLocationUseCase()
def post_post_user_use_case() -> PostUserUseCase:
    return PostUserUseCase()


