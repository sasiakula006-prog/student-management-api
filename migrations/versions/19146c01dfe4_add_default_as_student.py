"""add default as student

Revision ID: 19146c01dfe4
Revises: 57e509793e18
Create Date: 2026-12-21 01:19:53.928748

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '19146c01dfe4'
down_revision: Union[str, Sequence[str], None] = '57e509793e18'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None



def upgrade() -> None:
    op.alter_column(
            'users',
            'role',
            existing_type=sa.String(length=20),
            server_default = "students",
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