# FastApi Blog API

Simple backend API build with FastApi

## Features

- Users API
- Posts API
- User posts relationship
- CRUD operations

---

## Tech Stack

- Python
- FastAPI
- Pydentic

---

## Run project

'''bash
uvicorn main:app --reload
'''

---

## Endpoints

### Users

GET /users
POST /users
GET /users/{id}
PUT /users/{id}
DELETE /users/{id}
GET /users/{id}/posts

---

### Posts

GET /posts
POST /posts
GET /posts/{id}
PUT /posts/{id}
DELETE /posts/{id}

---

## Project structure

Project/

|-- main
|-- data
|-- models
|-- routes/
|   |_ user
|   |_ post
|-- services/
|   |_ user_logic
|   |_ post_logic

---

## Status

Learning backend development with FastAPI.

