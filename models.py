from pydantic import BaseModel
from typing import Optional

class LoginData(BaseModel):
    username: str
    password: str

class Movietop(BaseModel):
    id: int
    name: str
    cost: int
    director: str
    is_available: bool
    cover_url: Optional[str] = None
    description_url: Optional[str] = None