import requests
import json


# weather information
city = "Dhaka"
url = f"https://wttr.in/{city}?format=j1"

response = requests.get(url)

if response.status_code == 200:
    data = json.loads(response.text)
    current = data["current_condition"][0]
    temperature = current["temp_C"]
    description = current["weatherDesc"][0]["value"]
    humidity = current["humidity"]
    wind_speed = current["windspeedKmph"]
    print(f"Weather Information\n\nCity: {city}\nTemperature: {temperature}°C\nWeather: {description}\nHumidity: {humidity}%\nWind Speed: {wind_speed} km/h")
else:
    print("Error! Could not get weather data")