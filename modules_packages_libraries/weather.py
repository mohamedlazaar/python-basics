import requests

API_KEY = "API_KEY_HERE"
CITY = "Meknes"
BASE_URL = "http://api.weatherapi.com/v1/current.json"


def get_weather(city):
    params = {
        "key": API_KEY,
        "q": city,
        "aqi": "no"
    }

    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()

        temp_c = data["current"]["temp_c"]
        condition = data["current"]["condition"]["text"]

        print(f"Weather in {city}: {temp_c}°C, {condition}")

    else:
        print("Error fetching weather:", response.status_code, response.text)

get_weather(CITY)