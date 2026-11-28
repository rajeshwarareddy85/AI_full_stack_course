from typing import List,Optional
from pydantic import BaseModel

class Address(BaseModel):
    street:str
    city:str
    postal_code:str


class user(BaseModel):
    id:int
    name:str
    address:Address


address=Address(street="nandyala",city="kurnool",postal_code="518593")

us=user(id=12,name="rajesh",address=address)
print(us)