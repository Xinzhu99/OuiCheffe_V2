from fastapi import Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload
from ouicheffe_back.db.database import get_async_session
from ouicheffe_back.repositories.base import BaseRepository

from ouicheffe_back.models import SelectedRecipe, Recipe


class MenuRepository(BaseRepository):

    async def get_recipe(self, recipe_id: int) -> Recipe | None:
            return await self.session.get(Recipe, recipe_id)

    async def add_to_menu(self, brigade_id: int, recipe_id: int, servings: int) -> SelectedRecipe:
        selected_recipe = SelectedRecipe(
            recipe_id=recipe_id, 
            brigade_id=brigade_id,
            selected_servings=servings,
            )
        
        self.session.add(selected_recipe)
        await self.session.commit()
        await self.session.refresh(selected_recipe)
        return selected_recipe

    


   

async def get_menu_repository(session: AsyncSession = Depends(get_async_session)) -> MenuRepository:
    return MenuRepository(session)
