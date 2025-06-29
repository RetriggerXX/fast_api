from pydantic import BaseModel
from sqlalchemy.testing.suite.test_reflection import users

users = [
    {
        "email": "dasdasd",
        "first_name": "dadsdas",
        "last_name": "dsada"
    }
]

class UserListSchema(BaseModel):
    email: str
    first_name: str
    last_name: str
    is_superuser: bool | None = None
    is_active: bool | None = None