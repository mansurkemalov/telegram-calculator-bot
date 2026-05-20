import requests


def get_weather(city):
    try:
        url = f"https://wttr.in/{city}?format=3"
        response = requests.get(url, timeout=5)
        response.encoding = "utf-8"

        return response.text

    except requests.exceptions.RequestException:
        return "Ошибка получения погоды"
