"""Practice 4: Weather App using the OpenWeather API.

Setup:
  1. Create a free account at https://openweathermap.org and copy your API key
     (new keys can take a little while to become active).
  2. Set it as an environment variable (don't write it in the code):
       Windows (cmd):  set OPENWEATHER_API_KEY=your_key
       Mac/Linux:      export OPENWEATHER_API_KEY=your_key
  3. Install requests:  pip install requests
"""

import os

import requests

API_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city, api_key):
    params = {"q": city, "appid": api_key, "units": "metric"}
    response = requests.get(API_URL, params=params, timeout=10)
    if response.status_code == 404:
        raise ValueError(f"City '{city}' not found.")
    if response.status_code == 401:
        raise ValueError("Invalid API key.")
    response.raise_for_status()
    return response.json()


def show_weather(data):
    print(f"\nWeather in {data['name']}, {data['sys']['country']}")
    print(f"Condition  : {data['weather'][0]['description'].title()}")
    print(f"Temperature: {data['main']['temp']} °C (feels like {data['main']['feels_like']} °C)")
    print(f"Humidity   : {data['main']['humidity']} %")
    print(f"Wind speed : {data['wind']['speed']} m/s")


def main():
    api_key = os.environ.get("OPENWEATHER_API_KEY")
    if not api_key:
        print("Set the OPENWEATHER_API_KEY environment variable first (see the top of this file).")
        return

    print("=== Weather App ===")
    while True:
        city = input("\nEnter city name (or 'q' to quit): ").strip()
        if city.lower() == "q":
            print("Goodbye!")
            break
        if not city:
            continue
        try:
            show_weather(get_weather(city, api_key))
        except ValueError as e:
            print(f"Error: {e}")
        except requests.exceptions.RequestException as e:
            print(f"Network/API error: {e}")


if __name__ == "__main__":
    main()
