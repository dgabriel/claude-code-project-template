"""initial (empty) revision

Anchors the migration chain so `alembic upgrade head` works from day one and
CI's upgrade → downgrade → upgrade round-trip has something to prove. Replace
`pass` with real schema operations in your next revision — don't edit this one.

Revision ID: 0001
Revises:
Create Date: 2026-07-10

"""

from typing import Sequence, Union

# revision identifiers, used by Alembic.
revision: str = "0001"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
