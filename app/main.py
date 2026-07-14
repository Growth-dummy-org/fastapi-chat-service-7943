from fastapi import FastAPI

from . import store
from .models import Chat

# build variant 4
app = FastAPI(title="Chat service", version="0.1.4")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/chats")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/chats")
def create(item: Chat):
    store.add(item.name)
    return item
