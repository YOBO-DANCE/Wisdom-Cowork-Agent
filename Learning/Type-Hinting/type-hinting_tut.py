from typing import NewType

name: str = "YOBO"
age: int = 29

RGB = NewType("RGB", tuple[int, int, int])

fav_color: RGB = (255, 0, 0)

type User = dict[str, str | int | None | RGB]

def create_user(name: str, age: int | None) -> User:
    email = f"{name.lower()}@example.com"
    return {
        "name": name,
        "age": age,
        "email": email,
        "fav_color": fav_color
    }

print(create_user(name, age))