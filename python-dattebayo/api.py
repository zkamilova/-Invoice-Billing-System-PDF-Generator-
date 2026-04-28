# 📦 API Backend (Mini Instagram Clone) - FastAPI

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# In-memory database
users = {}
posts = {}

class User(BaseModel):
    username: str
    password: str

class Post(BaseModel):
    username: str
    content: str

@app.post("/register")
def register(user: User):
    if user.username in users:
        return {"error": "User already exists"}
    users[user.username] = user.password
    return {"message": "User created successfully"}

@app.post("/login")
def login(user: User):
    if users.get(user.username) == user.password:
        return {"message": "Login successful"}
    return {"error": "Invalid credentials"}

@app.post("/post")
def create_post(post: Post):
    if post.username not in posts:
        posts[post.username] = []
    posts[post.username].append(post.content)
    return {"message": "Post created"}

@app.get("/posts/{username}")
def get_posts(username: str):
    return {"posts": posts.get(username, [])}