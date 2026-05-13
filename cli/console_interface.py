from datetime import datetime
from database.connection import SessionLocal
from services.weather_service import WeatherService


def run_console():
    session = SessionLocal()

    try:
        country = input("Введіть країну: ")
        date_input = input("Введіть дату у форматі YYYY-MM-DD: ")

        date = datetime.strptime(date_input, "%Y-%m-%d").date()

        service = WeatherService(session)
        results = service.get_weather(country, date)

        if not results:
            print("Дані не знайдено.")
            return

        for weather, wind in results:
            print("\n--- Погода ---")
            print(f"Країна: {weather.country}")
            print(f"Місто: {weather.location_name}")
            print(f"Дата оновлення: {weather.last_updated}")
            print(f"Схід сонця: {weather.sunrise}")

            print("\n--- Вітер ---")
            print(f"Швидкість вітру: {wind.wind_kph} км/год")
            print(f"Швидкість вітру: {wind.wind_mph} миль/год")
            print(f"Напрям вітру: {wind.wind_direction.value if wind.wind_direction else 'Немає даних'}")
            print(f"Градус вітру: {wind.wind_degree}")
            print(f"Пориви: {wind.gust_kph} км/год")

            if wind.should_go_outside:
                print("Чи варто виходити на вулицю: Так")
            else:
                print("Чи варто виходити на вулицю: Ні")

    finally:
        session.close()