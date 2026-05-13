from sqlalchemy import Column, Integer, String, Date, Time
from sqlalchemy.orm import relationship
from models.base import Base


class Weather(Base):
    __tablename__ = "weather"

    id = Column(Integer, primary_key=True, index=True)

    country = Column(String(100), nullable=False)
    location_name = Column(String(100), nullable=True)

    last_updated = Column(Date, nullable=False)
    sunrise = Column(Time, nullable=True)

    wind = relationship("Wind", back_populates="weather", uselist=False)