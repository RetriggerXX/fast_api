from sqlalchemy.ext.asyncio import AsyncSession

from src.account.schemas.user import CreateUserSchema, users
from src.account.models import User
from sqlalchemy import Select

class UserRepository():
    def __init__(self, session:AsyncSession):
        self.session = session

    async def create(self,user_schema : CreateUserSchema):
        user = User(
            first_name=user_schema.first_name,
            last_name= user_schema.last_name,
            email=user_schema.email,
            role_id=user_schema.role_id,
        )
        self.session.add(user)
        await self.session.commit()
        user = await self.session.flush()
        return user


    def upgrade(self):
        pass

    def get(self):
        pass

    async def get_list(self):
        query = Select(User)
        result = await self.session.execute(query)
        return result.scalars().all()
