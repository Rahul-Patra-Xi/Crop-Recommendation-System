import requests

def get_weather(location):
    api_key = "e86b627dd91ff525a52ebdf09bba8880"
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