from typing import Optional

from pydantic import BaseModel


users = [
    {
        "email": "dasdasd",
        "first_name": "dadsdas",
        "last_name": "dsada",
        "role_id": 2
    }
]

class UserListSchema(BaseModel):
    email: str
    first_name: str
    last_name: str
    role_id: int


class BaseUserSchema(BaseModel):
    email: str
    first_name: str
    last_name: str
    role_id: int



class UpdateUserSchema(BaseModel):
    first_name: str
    last_name: str
    role_id: int


class CreateUserSchema(BaseUserSchema):
    pass

