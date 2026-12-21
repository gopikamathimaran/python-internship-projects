import requests
import os
from dotenv import load_dotenv
from datetime import datetime

# Load API Key from .env file
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5"


def get_weather(city):

    url = f"{BASE_URL}/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 404:
            print("\nCity not found! Please enter a valid city.")
            return None

        if response.status_code == 401:
            print("\nInvalid API Key or API Key is not active yet.")
            return None

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException:
        print("\nNetwork problem. Please check your internet connection.")
        return None


def get_forecast(city):

    url = f"{BASE_URL}/forecast"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        daily_forecast = {}

        for item in data["list"]:

            date = item["dt_txt"].split(" ")[0]

            if date not in daily_forecast:
                daily_forecast[date] = item

        return daily_forecast

    except requests.exceptions.RequestException:
        print("\nUnable to fetch weather forecast.")
        return None


def display_weather(data):

    print("\n" + "=" * 40)
    print("       CURRENT WEATHER REPORT")
    print("=" * 40)

    print("City:", data.get("name", "N/A"))

    main = data.get("main", {})
    weather = data.get("weather", [{}])[0]
    wind = data.get("wind", {})

    print("Temperature:", main.get("temp", "N/A"), "°C")
    print("Humidity:", main.get("humidity", "N/A"), "%")
    print("Weather:", weather.get("description", "N/A"))
    print("Wind Speed:", wind.get("speed", "N/A"), "m/s")

    print("=" * 40)


def display_forecast(forecast):

    if not forecast:
        return

    print("\n          5 DAY WEATHER FORECAST")
    print("-" * 55)
    print(f"{'Date':<15}{'Temperature':<18}{'Weather'}")
    print("-" * 55)

    for date, item in list(forecast.items())[:5]:

        temperature = item["main"].get("temp", "N/A")
        description = item["weather"][0].get("description", "N/A")

        print(f"{date:<15}{str(temperature) + ' °C':<18}{description}")

    print("-" * 55)


def main():

    print("\n" + "=" * 40)
    print("       PYTHON WEATHER APPLICATION")
    print("=" * 40)

    if not API_KEY:
        print("API Key not found! Check your .env file.")
        return

    while True:

        city = input("\nEnter city name (press Enter to exit): ").strip()

        if city == "":
            print("\nThank you for using Weather App!")
            break

        weather_data = get_weather(city)

        if weather_data:

            display_weather(weather_data)

            forecast_data = get_forecast(city)

            if forecast_data:
                display_forecast(forecast_data)


if __name__ == "__main__":
    main()