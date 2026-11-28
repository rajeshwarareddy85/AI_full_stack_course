from pydantic import BaseModel

class user(BaseModel):
    id:int
    name:str
    is_active:bool

input={"id":'101',"name":'345',"is_active":34}

user=user(**input)
print(user)