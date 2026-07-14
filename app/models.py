from pydantic import BaseModel


class Chat(BaseModel):
    id: int
    name: str
    done: bool = False
    tags: str | None = None
