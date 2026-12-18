import requests

URL = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 40.4093,   # Bakı
    "longitude": 49.8671,
    "current_weather": True,
}


def get_weather():
    response = requests.get(URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()["current_weather"]


if __name__ == "__main__":
    weather = get_weather()
    print("Şəhər: Bakı")
    print(f"Temperatur: {weather['temperature']} °C")
    print(f"Külək sürəti: {weather['windspeed']} km/saat")
    print(f"Vaxt: {weather['time']}")