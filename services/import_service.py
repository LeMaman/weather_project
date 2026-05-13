import pandas as pd
from datetime import datetime
from models.weather_raw import WeatherRaw, WindDirection


def parse_date(value):
    if pd.isna(value):
        return None

    return pd.to_datetime(value).date()


def parse_time(value):
    if pd.isna(value):
        return None

    try:
        return datetime.strptime(str(value), "%I:%M %p").time()
    except ValueError:
        return None


def parse_wind_direction(value):
    if pd.isna(value):
        return None

    value = str(value).strip()

    try:
        return WindDirection(value)
    except ValueError:
        return None


def import_weather_csv(session, csv_path):
    df = pd.read_csv(csv_path)

    for _, row in df.iterrows():
        weather = WeatherRaw(
            country=row.get("country"),
            location_name=row.get("location_name"),

            last_updated=parse_date(row.get("last_updated")),
            sunrise=parse_time(row.get("sunrise")),

            wind_mph=row.get("wind_mph"),
            wind_kph=row.get("wind_kph"),
            wind_degree=row.get("wind_degree"),
            wind_direction=parse_wind_direction(row.get("wind_direction")),
            gust_mph=row.get("gust_mph"),
            gust_kph=row.get("gust_kph"),
        )

        session.add(weather)

    session.commit()