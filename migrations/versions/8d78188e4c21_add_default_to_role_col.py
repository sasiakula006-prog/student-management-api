"""add default to role col

Revision ID: 8d78188e4c21
Revises: 28b58a873681
Create Date: 2026-12-21 00:55:06.927317

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8d78188e4c21'
down_revision: Union[str, Sequence[str], None] = '28b58a873681'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column(
            'users',
            'role',
            existing_type=sa.String(length=20),
            server_default=None,
            existing_nullable=False
        )


def downgrade() -> None:
    op.alter_column(
            'users',
            'role',
            existing_type=sa.String(length=20),
            server_default=None,
            existing_nullable=False
        )