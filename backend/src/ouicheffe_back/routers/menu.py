from fastapi import APIRouter, Depends, HTTPException, status
from ouicheffe_back.routers.dependencies import get_current_user
from ouicheffe_back.schema.schema import AddToMenuRequest, MenuResponse, SelectedRecipeResponse
from ouicheffe_back.services.menu import MenuService, get_menu_service
from ouicheffe_back.utils.exceptions import RecipeNotFoundException

menu_router = APIRouter(
    prefix="/menu",
    tags=["menu"],
)


@menu_router.post(
    "", response_model=SelectedRecipeResponse, status_code=status.HTTP_201_CREATED
)
async def add_to_menu(
    data: AddToMenuRequest,
    service: MenuService = Depends(get_menu_service),
    current_user: dict = Depends(get_current_user),
):
    try:
        return await service.add_to_menu(
            current_user.brigade_id, data.recipe_id, data.servings
        )

    except RecipeNotFoundException as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Recette introuvable"
        ) from exc

@menu_router.get("", response_model=list[MenuResponse])
async def get_menu(
    service: MenuService = Depends(get_menu_service),
    current_user: dict = Depends(get_current_user),
):
    return await service.get_menu(current_user.brigade_id)
