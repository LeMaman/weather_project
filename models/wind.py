import enum
from sqlalchemy import Column, Integer, Float, Boolean, ForeignKey, Enum
from sqlalchemy.orm import relationship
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


class Wind(Base):
    __tablename__ = "wind"

    id = Column(Integer, primary_key=True, index=True)

    weather_id = Column(Integer, ForeignKey("weather.id"), nullable=False)

    wind_mph = Column(Float, nullable=True)
    wind_kph = Column(Float, nullable=True)
    wind_degree = Column(Integer, nullable=True)
    wind_direction = Column(Enum(WindDirection), nullable=True)
    gust_mph = Column(Float, nullable=True)
    gust_kph = Column(Float, nullable=True)

    should_go_outside = Column(Boolean, nullable=False, default=True)

    weather = relationship("Weather", back_populates="wind")