"""fas

Revision ID: b78093f58b0a
Revises: 19146c01dfe4
Create Date: 2026-12-21 01:21:44.118243

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b78093f58b0a'
down_revision: Union[str, Sequence[str], None] = '19146c01dfe4'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column(
            'users',
            'role',
            existing_type=sa.String(length=20),
            server_default = "student",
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