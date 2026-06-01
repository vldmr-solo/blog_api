from fastapi import APIRouter, HTTPException
from models import UserCreate
from data import users
from services.user_logic import find_user, find_user_posts


router = APIRouter(prefix="/users")


@router.get("")
def get_users():
    return users


@router.get("/{user_id}")
def get_user_by_id(user_id: int):
    user = find_user(user_id)

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user


@router.post("")
def create_user(data: UserCreate):
    new_user = {
        "id": len(users) + 1,
        "name": data.name,
        "email": data.email
    }

    users.append(new_user)

    return new_user


@router.put("/{user_id}")
def update_user(user_id: int, data: UserCreate):
    user = find_user(user_id)

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    
    user["name"] = data.name
    user["email"] = data.email

    return user


@router.get('/{user_id}/posts')
def get_users_posts_by_id(user_id: int):
    user = find_user(user_id)

    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    
    user_posts = find_user_posts(user_id)
    
    return user_posts


@router.delete("/{user_id}")
def delete_user(user_id: int):
    user = find_user(user_id)

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    
    users.remove(user)

    return {"message": "User deleted successfully"}