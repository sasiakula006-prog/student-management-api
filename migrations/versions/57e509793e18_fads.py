"""fads

Revision ID: 57e509793e18
Revises: 8d78188e4c21
Create Date: 2026-12-21 01:08:19.640661

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '57e509793e18'
down_revision: Union[str, Sequence[str], None] = '8d78188e4c21'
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