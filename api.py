import requests
import os

def get_weather(location):
    api_key = "500d5fad9e2400ad16ab75eae20f274c"
    # api_key = os.getenv("OPEN_WEATHER_API")
    url =  "https://api.openweathermap.org/data/2.5/weather"
    
    params={
            "q": location,
            "appid": api_key,
            "units": "metric"
        }
    
    response = requests.get(url, params = params)
    response.raise_for_status()

    data = response.json()

    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    
    rain_data = data.get("rain", {})
    rainfall = rain_data.get("1h",rain_data.get("3h",0.0))
    
    return {"temperature": temperature,
            "humidity":humidity,
            "rainfall":rainfall
            }