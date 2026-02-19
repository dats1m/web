from flask import Flask
import requests


def weather_city(city_name):
    weather_url = "http://api.worldweatheronline.com/premium/v1/weather.ashx"
    params = {
        "key": "78960884383b45bbb6592006260602",
        "q": city_name,
        "format": "json",
        "num_of_days": 1,
        "lang": 'ru'
    }
    try:
        result = requests.get(weather_url, params=params)
        weather = result.json()
        if "data" in weather:
            if "current_condition" in weather["data"]:
                try:
                    return weather["data"]["current_condition"][0]
                except(IndexError, TypeError):
                    return False
    except(requests.RequestException, ValueError):
        print("Сетевая ошибка")
        return False
    return False
if __name__ == "__main__":
    print(weather_city("Smolensk,Russia")) 