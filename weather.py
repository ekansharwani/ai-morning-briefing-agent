# weather.py
import os
import requests

def get_weather(api_key, city="Kharagpur"): # MODIFIED: Added city parameter
    """Gets the current weather for a specified city."""
    print(f"Fetching weather data for {city}...")
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    
    params = {
        'q': city,
        'appid': api_key,
        'units': 'metric' # For Celsius
    }

    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        data = response.json()
        
        description = data['weather'][0]['description']
        temp = data['main']['temp']
        
        return f"The current weather in {city} is {temp}°C with {description}."
        
    except requests.exceptions.RequestException:
        return f"Could not fetch weather for {city}. Please check the city name."
    except KeyError:
        return "Error: Could not parse weather data."