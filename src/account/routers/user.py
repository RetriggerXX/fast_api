from fastapi import APIRouter, Depends


from src.account.schemas.user import UserListSchema, CreateUserSchema

from src.account.services.user import UserService


from sqlalchemy.ext.asyncio import AsyncSession


from src.core.orm.db import get_sync_session

router = APIRouter(
    prefix="/users",
    tags= ["Users"]
)



@router.get("/get_all",  response_model=list[UserListSchema])
async def get_all(
        session: AsyncSession = Depends(get_sync_session)
):
    user_service = UserService(session=session)
    return await  user_service.get_all()


@router.post("/create", response_model=UserListSchema)
async def create_user_handler(
        payload: CreateUserSchema,
        session: AsyncSession = Depends(get_sync_session)
):

    user_service = UserService(session=session)
    return await user_service.create(user_schema=payload)

