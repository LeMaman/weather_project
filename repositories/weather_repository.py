from models.weather import Weather
from models.wind import Wind


class WeatherRepository:
    def __init__(self, session):
        self.session = session

    def get_weather_by_country_and_date(self, country, date):
        return (
            self.session.query(Weather, Wind)
            .join(Wind, Weather.id == Wind.weather_id)
            .filter(Weather.country == country)
            .filter(Weather.last_updated == date)
            .all()
        )