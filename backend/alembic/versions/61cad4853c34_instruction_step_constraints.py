"""instruction step constraints

Revision ID: 61cad4853c34
Revises: b6cf7b494044
Create Date: 2026-12-29 15:32:54.402339

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '61cad4853c34'
down_revision: Union[str, Sequence[str], None] = 'b6cf7b494044'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_unique_constraint('unique_recipe_step', 'instructions', ['recipe_id', 'step'])
    op.create_check_constraint('positive_step', 'instructions', 'step > 0')


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint('positive_step', 'instructions', type_='check')
    op.drop_constraint('unique_recipe_step', 'instructions', type_='unique')
