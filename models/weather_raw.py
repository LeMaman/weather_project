import enum
from sqlalchemy import Column, Integer, String, Float, Date, Time, Enum
from models.base import Base


class WindDirection(enum.Enum):
    N = "N"
    NNE = "NNE"
    NE = "NE"
    ENE = "ENE"
    E = "E"
    ESE = "ESE"
    SE = "SE"
    SSE = "SSE"
    S = "S"
    SSW = "SSW"
    SW = "SW"
    WSW = "WSW"
    W = "W"
    WNW = "WNW"
    NW = "NW"
    NNW = "NNW"


class WeatherRaw(Base):
    __tablename__ = "weather_raw"

    id = Column(Integer, primary_key=True, index=True)

    country = Column(String(100), nullable=False)
    location_name = Column(String(100), nullable=True)

    last_updated = Column(Date, nullable=False)
    sunrise = Column(Time, nullable=True)

    wind_mph = Column(Float, nullable=True)
    wind_kph = Column(Float, nullable=True)
    wind_degree = Column(Integer, nullable=True)
    wind_direction = Column(Enum(WindDirection), nullable=True)
    gust_mph = Column(Float, nullable=True)
    gust_kph = Column(Float, nullable=True)