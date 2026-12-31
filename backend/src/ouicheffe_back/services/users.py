from fastapi import Depends

from ouicheffe_back.models import User
from ouicheffe_back.schema.schema import RegisterUserSchema
from ouicheffe_back.repositories.users import UserRepository, get_user_repository
from ouicheffe_back.core.security import get_hashed_password, verify_password
from ouicheffe_back.utils.exceptions import (
    InvalidPasswordException,
    UserAlreadyExistsException,
)


class UserService:
    def __init__(self, user_repo: UserRepository = Depends(get_user_repository)):
        self.user_repo = user_repo

    async def register(self, data: RegisterUserSchema) -> User:
        if await self.user_repo.get_by_email(data.email):
            raise UserAlreadyExistsException(data.email)
        user_dict = data.model_dump(exclude={"password"})
        user_dict["hashed_password"] = get_hashed_password(data.password)
        return await self.user_repo.create(user_dict)

    async def get_by_email(self, email: str) -> User | None:
        return await self.user_repo.get_by_email(email)

    async def update_password(
        self, user: User, old_password: str, new_password: str
    ) -> User:
        if not verify_password(old_password, user.hashed_password):
            raise InvalidPasswordException()
        await self.user_repo.update_password(user, get_hashed_password(new_password))

    async def update_name(self, user: User, name: str) -> User:
        return await self.user_repo.update_name(user, name)


async def get_user_service(repo: UserRepository = Depends(get_user_repository)):
    return UserService(repo)
