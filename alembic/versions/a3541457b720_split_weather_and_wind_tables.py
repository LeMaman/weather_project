"""split weather and wind tables

Revision ID: a3541457b720
Revises: fa92c4541a62
Create Date: 2026-05-13 22:50:12.221483

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a3541457b720'
down_revision: Union[str, None] = 'fa92c4541a62'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.create_table(
        "weather",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("country", sa.String(length=100), nullable=False),
        sa.Column("location_name", sa.String(length=100), nullable=True),
        sa.Column("last_updated", sa.Date(), nullable=False),
        sa.Column("sunrise", sa.Time(), nullable=True),
    )

    op.create_table(
        "wind",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("weather_id", sa.Integer(), sa.ForeignKey("weather.id"), nullable=False),
        sa.Column("wind_mph", sa.Float(), nullable=True),
        sa.Column("wind_kph", sa.Float(), nullable=True),
        sa.Column("wind_degree", sa.Integer(), nullable=True),
        sa.Column("wind_direction", sa.String(length=10), nullable=True),
        sa.Column("gust_mph", sa.Float(), nullable=True),
        sa.Column("gust_kph", sa.Float(), nullable=True),
    )

    op.execute("""
        INSERT INTO weather (id, country, location_name, last_updated, sunrise)
        SELECT id, country, location_name, last_updated, sunrise
        FROM weather_raw
    """)

    op.execute("""
        INSERT INTO wind (
            weather_id,
            wind_mph,
            wind_kph,
            wind_degree,
            wind_direction,
            gust_mph,
            gust_kph
        )
        SELECT 
            id,
            wind_mph,
            wind_kph,
            wind_degree,
            wind_direction,
            gust_mph,
            gust_kph
        FROM weather_raw
    """)


def downgrade():
    op.drop_table("wind")
    op.drop_table("weather")