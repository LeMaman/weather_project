"""add should_go_outside to wind

Revision ID: 46d167d509a7
Revises: a3541457b720
Create Date: 2026-05-13 22:56:02.985991

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '46d167d509a7'
down_revision: Union[str, None] = 'a3541457b720'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column(
        "wind",
        sa.Column(
            "should_go_outside",
            sa.Boolean(),
            nullable=True
        )
    )

    op.execute("""
        UPDATE wind
        SET should_go_outside =
            CASE
                WHEN wind_kph <= 36 AND gust_kph <= 50 THEN TRUE
                ELSE FALSE
            END
    """)

    op.alter_column(
        "wind",
        "should_go_outside",
        existing_type=sa.Boolean(),
        nullable=False,
        server_default=sa.text("1")
    )


def downgrade():
    op.drop_column("wind", "should_go_outside")