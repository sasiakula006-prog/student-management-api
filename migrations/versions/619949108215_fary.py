"""fary

Revision ID: 619949108215
Revises: b78093f58b0a
Create Date: 2026-12-21 01:25:24.534445

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '619949108215'
down_revision: Union[str, Sequence[str], None] = 'b78093f58b0a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
