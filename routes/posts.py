from fastapi import APIRouter, HTTPException
from data import posts      
from models import PostCreate, PostUpdate
from services.user_logic import find_user
from services.post_logic import find_post


router = APIRouter(prefix="/posts")


@router.get("")
def get_all_posts():
    return posts


@router.get("/{post_id}")
def get_post_by_id(post_id: int):
    post = find_post(post_id)

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    return post


@router.post("")
def create_post(data: PostCreate):
    user_id = data.author_id

    post = {
        "id": len(posts) + 1,
        "title": data.title,
        "content": data.content,
        "author_id": user_id
    }

    user = find_user(user_id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    posts.append(post)

    return post


@router.put("/{post_id}")
def update_post(post_id: int, data: PostUpdate):
    post = find_post(post_id)

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    post["title"] = data.title
    post["content"] = data.content

    return post


@router.delete("/{post_id}")
def delete_post(post_id: int):
    post = find_post(post_id)

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    posts.remove(post)

    return {"message": "Post deleted successfully"}