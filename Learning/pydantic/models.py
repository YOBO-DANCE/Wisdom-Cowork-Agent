from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Optional, Literal

class CatagoryStr(BaseModel):
    category: Literal["starter", "dessert", "main course", "beverage"]

class Model(BaseModel):
    # Field : Type
    id : int = Field(..., description="Required; Item's ID")
    name : str = Field (..., min_length=3, max_length=100, description="Required; Item's name")
    price : int | float = Field(..., description="Item's Price", gt=0)
    category : Optional[CatagoryStr] = None
    is_available : bool = Field(...)
    description : str = Field(default="Good Quality and Tasty Dish")

    #field_validator
    @field_validator('name')
    @classmethod
    def clean_title(cls, value):
        return value.title()

    #model_validator
    @model_validator(mode='after')
    def sorter(self):
        if self.is_available and self.price <= 0:
            raise('Available item must have price greater than 0')
        return self



reso_item = Model(id=1, name="LASSI", price="60", category=CatagoryStr(category="beverage"), is_available="True")

print(reso_item)