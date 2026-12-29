from fastapi import APIRouter, Depends
from ouicheffe_back.schema.schema import RecipesResponse
from ouicheffe_back.services.recipes import RecipesService, get_recipe_service

home_router = APIRouter(
    prefix="",
    tags=["home"],
)

@home_router.get("/", response_model=list[RecipesResponse])
async def get_recipes(
    tag_id: int | None = None,
    search: str | None = None,
    service: RecipesService = Depends(get_recipe_service)
    ):
    return await service.get_all_recipes(tag_id, search)
