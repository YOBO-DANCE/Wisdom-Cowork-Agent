from datetime import datetime
# from dataclasses import dataclass
from pydantic import BaseModel, ValidationError

class User(BaseModel):
    uidn: int | None = None
    username: str
    password: str
    pin: int
    email: str | None = None
    bio: str = ""
    is_active: bool = True
    full_name: str | None = None


user1 = User(
    uidn=89346983764,
    username="Manhattan",
    password="234252",
    pin=56732,
    email="TH@gmail.com",
    bio="Hello",
    is_active=True,
    full_name="TH"
    )

print(user1.model_dump_json(indent=4))