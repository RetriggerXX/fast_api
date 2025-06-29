from fastapi import APIRouter
from src.account.schemas.user import users

router = APIRouter(
    prefix="/users",
    tags= ["Users"]
)


@router.get("/health")
def health_handler():
    return {"work": "success"}

@router.get("/")
def get_users_handler():
    return users