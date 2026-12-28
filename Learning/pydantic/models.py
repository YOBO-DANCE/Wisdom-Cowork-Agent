from pydantic import BaseModel, Field
from typing import Optional

class Model(BaseModel):
    # Field : Type
    id : int = Field(..., max_digits=3, description="Required; Item's ID")
    name : str = Field (..., min_length=3, max_length=100, description="Required; Item's name")
    price : int | float = Field(..., max_digits=5, description="Item's Price")
    category : Optional[str] = None
    is_available : bool = Field(...)
    description : str = Field(default="Good Quality and Tasty Dish")

reso_item = Model(id=1, name="Lassi", price="23.9", is_available="True")

print(reso_item)