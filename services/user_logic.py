from data import users, posts


def find_user(user_id: int):
    for u in users:
        if u["id"] == user_id:
            return u
        
    return None


def find_user_posts(user_id: int):
    user_posts = []

    for post in posts:
        if post['author_id'] == user_id:
            user_posts.append(post)
    
    return user_posts