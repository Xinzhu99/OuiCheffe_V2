from fastapi import APIRouter, Depends, HTTPException, status
from ouicheffe_back.auth.dependencies import get_current_user
from ouicheffe_back.schema.schema import UserResponse, RegisterUserSchema
from ouicheffe_back.services.users import UserService, get_user_service

user_router = APIRouter(
    prefix="/users",
    tags=["users"],
)



@user_router.get("/get/me/", response_model=UserResponse)
async def get_me(current_user = Depends(get_current_user)):
    return current_user