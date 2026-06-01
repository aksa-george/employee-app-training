"""init~

Revision ID: 260ca0fa885b
Revises: 89ba838b0dc6
Create Date: 2026-05-28 17:09:39.723571

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '260ca0fa885b'
down_revision: Union[str, Sequence[str], None] = '89ba838b0dc6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
