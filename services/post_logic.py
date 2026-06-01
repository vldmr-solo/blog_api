from data import posts


def find_post(post_id: int):
    for post in posts:
        if post['id'] == post_id:
            return post
        
    return None

    