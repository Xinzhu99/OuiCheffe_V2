from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel
from pydantic import BaseModel, ConfigDict, EmailStr, Field

from ouicheffe_back.models.models import SelectedRecipeStatus


class TokenType(str, Enum):
    ACCESS = "access"
    REFRESH = "refresh"


class TokenPayload(BaseModel):
    sub: str
    exp: float
    iat: float
    type: str


class SignInRequest(BaseModel):
    email: str
    password: str


class RegisterUserSchema(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr  # rejects "abc" with a 422
    password: str = Field(
        min_length=8
    )  # no role, no brigade_id: the client doesn't choose them


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr
    role: str
    brigade_id: int
    is_active: bool


class TagResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str


class RecipesResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    prep_time: int
    servings: int
    image_url: str | None = None  # nullable dans le modèle
    tags: Optional[list[TagResponse]]


class InstructionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    step: int
    instruction: str


class IngredientResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    unit: str


class RecipeIngredientResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    quantity: float
    ingredient: IngredientResponse


class RecipeDetailsResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    prep_time: int
    servings: int
    image_url: str | None = None  # nullable dans le modèle
    tags: Optional[list[TagResponse]]
    instructions: list[InstructionResponse]
    ingredients: list[RecipeIngredientResponse]


class ChangePasswordRequest(BaseModel):
    old_password: str
    new_password: str = Field(min_length=8)


class UpdateNameRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=1, max_length=100)


class AddToMenuRequest(BaseModel):
    recipe_id: int
    servings: int = Field(gt=0)


class SelectedRecipeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    recipe_id: int
    selected_servings: int
    created_at: datetime
    status: SelectedRecipeStatus

class MenuResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    selected_servings: int
    recipe: RecipesResponse
    status: SelectedRecipeStatus