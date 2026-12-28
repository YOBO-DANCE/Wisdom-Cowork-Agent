from pydantic import BaseModel, Field, field_validator, model_validator, computed_field, ConfigDict
from typing import Optional, Literal

class CatagoryStr(BaseModel):
    category: Literal["starter", "dessert", "main course", "beverage"]

class Model(BaseModel):
    model_config = ConfigDict(
        extra="ignore",
        frozen=True,
        strict=False,
        validate_assignment=True
    )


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

    #computed fields
    @computed_field(return_type=float) # fig 1.1
    @property
    def price_tax(self):
        return round((5 / self.price) * 100)

    @computed_field
    @property
    def total_price(self) -> float | int: # same thing as fig 1.1
        return self.price + self.price_tax

    @computed_field
    @property
    def round_total_price(self) -> int: # same thing as fig 1.1
        return int(self.price + self.price_tax) # we accidentally rounded it off

    # TODO: Debug this section
    # @computed_field
    # @property
    # def symbol_rs(self) -> str:
    #     return self.price == "₹" + str(self.price)

reso_item = Model(id=1, name="LASSI", price="60.4", category=CatagoryStr(category="beverage"), is_available="True")

print(reso_item.model_dump()) # Can be used only in Python
print("")
print(reso_item.model_dump_json()) # For sending over the internet or use-case outside python