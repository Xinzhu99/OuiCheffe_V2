from fastapi import Depends
from ouicheffe_back.models import SelectedRecipe
from ouicheffe_back.repositories.menu import MenuRepository, get_menu_repository
from ouicheffe_back.utils.exceptions import RecipeNotFoundException


class MenuService:
    def __init__(self, menu_repo: MenuRepository):
        self.menu_repo = menu_repo

    async def add_to_menu(
        self, brigade_id: int, recipe_id: int, servings: int
    ) -> SelectedRecipe:
        if await self.menu_repo.get_recipe(recipe_id) is None:
            raise RecipeNotFoundException()
        return await self.menu_repo.add_to_menu(brigade_id, recipe_id, servings)
    
    #fonction pour recupérer le menu complet d'une brigade spécifique
    async def get_menu(self, brigade_id: int) -> list[SelectedRecipe]:
        return await self.menu_repo.get_menu(brigade_id)

async def get_menu_service(
    menu_repo: MenuRepository = Depends(get_menu_repository),
) -> MenuService:
    return MenuService(menu_repo)
