"""add default role to users

Revision ID: 28b58a873681
Revises: 7cf5d43ecd6d
Create Date: 2026-12-21 00:50:46.334103

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '28b58a873681'
down_revision: Union[str, Sequence[str], None] = '7cf5d43ecd6d'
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
    # ### end Alembic commands ###
