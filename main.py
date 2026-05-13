from database.connection import SessionLocal
from services.import_service import import_weather_csv


def main():
    session = SessionLocal()

    try:
        import_weather_csv(session, "data/GlobalWeatherRepository.csv")
        print("Дані успішно імпортовано в weather_raw.")
    finally:
        session.close()


if __name__ == "__main__":
    main()