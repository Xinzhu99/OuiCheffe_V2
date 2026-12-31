from fastapi import APIRouter, Depends, HTTPException, status
from ouicheffe_back.routers.dependencies import get_current_user
from ouicheffe_back.schema.schema import (
    ChangePasswordRequest,
    UpdateNameRequest,
    UserResponse,
)
from ouicheffe_back.services.users import UserService, get_user_service

from ouicheffe_back.utils.exceptions import InvalidPasswordException

user_router = APIRouter(
    prefix="/users",
    tags=["users"],
)


@user_router.get("/get/me/", response_model=UserResponse)
async def get_me(current_user=Depends(get_current_user)):
    return current_user


@user_router.patch("/me/password", status_code=status.HTTP_204_NO_CONTENT)
async def update_password(
    data: ChangePasswordRequest,
    user_service: UserService = Depends(get_user_service),
    current_user=Depends(get_current_user),
):
    try:
        await user_service.update_password(
            current_user, data.old_password, data.new_password
        )
    except InvalidPasswordException as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid password"
        ) from exc


@user_router.patch("/me/name", response_model=UserResponse)
async def update_name(
    data: UpdateNameRequest,
    user_service: UserService = Depends(get_user_service),
    current_user=Depends(get_current_user),
):
    return await user_service.update_name(current_user, data.name)
