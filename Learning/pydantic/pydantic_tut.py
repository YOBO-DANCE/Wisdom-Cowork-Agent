from re import Field
from datetime import datetime
from dataclasses import dataclass
from pydantic import BaseModel, ValidationError, Field

email_pattern = "^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.com$"

@dataclass
class User(BaseModel):
    username: str
    password: str
    pin: int
    email: str = Field(pattern=email_pattern)
    bio: str = ""
    is_active: bool = True


user1 = User(username="Manhattan", password="234252", pin=56732, email="TH@gmail.com")

print(user1)