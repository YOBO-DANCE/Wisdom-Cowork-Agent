name: str = "YOBO"

age: int = "13"

def create_user(name: str, age: int) -> dict:
    return {"name": name, "age": age}

create_user(name, age)