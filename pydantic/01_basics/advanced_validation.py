from pydantic import BaseModel, field_validator,model_validator
from datetime import datetime

class Person(BaseModel):
   first_name: str
   last_name: str

   @field_validator('first_name','last_name')
   def names_must_be_capital(cls,v):
        if not v.istitle():
            raise ValueError("Names must be capitalize")
        return v


class user(BaseModel):
    email:str

    @field_validator('email')
    def normalize_email(cls,v):
        return v.lower().strip()


class Product(BaseModel):
    price:str

    @field_validator('price',mode='before')
    def parse_price(cls,v):
        if isinstance(v,str):
            return float(v.replace('$','').replace(',',''))

        return v


class Daterange(BaseModel):
    start_date:datetime
    end_date:datetime

    @classmethod
    @model_validator(mode="after")
    def validate(self):
        if self.start_date >= self.end_date:
            raise ValueError('end_date must be after the start_date')
        return self


