from repositories.weather_repository import WeatherRepository


class WeatherService:
    def __init__(self, session):
        self.repository = WeatherRepository(session)

    def get_weather(self, country, date):
        return self.repository.get_weather_by_country_and_date(country, date)