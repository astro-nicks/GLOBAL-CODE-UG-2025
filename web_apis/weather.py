from pyowm.owm import OWM
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv('API_KEY')

owm = OWM(API_KEY)

location = input("Enter location: ")
Period = input("What period of the day is it? eg.Morning, Afternoon, etc.")

weather_manager = owm.weather_manager()

try:
    observation = weather_manager.weather_at_place(location)
    weather = observation.weather

    weather_status = weather.detailed_status
    weather_wind = weather.wind()
    weather_humidity = weather.humidity 
    weather_temperature = weather.temperature('celsius')

    forecast = f"""Good {Period}, everyone! Here's your weather update:

    Current weather conditions: The weather is currently {weather_status}, so make sure to prepare accordingly.

    Temperature: The temperature is currently {weather_temperature['temp']}°C. If you're heading out, you might want to dress in layers, especially if you're out in the evening.

    Wind conditions: Winds are coming in at {weather_wind['speed']} km/h, so it's a bit breezy out there, especially near open areas. Hold on to your hats if you're going outdoors!

    Humidity: The humidity is sitting at {weather_humidity}, which means it's comfortable right now. Keep that in mind if you’re planning to spend some time outside, as it could affect how you feel."""
    
    print(forecast)

except Exception as e:
    print(f"Error: Unable to retrieve weather for '{location}'. Please check the location and try again.")
    print(f"Detailed error: {e}")
