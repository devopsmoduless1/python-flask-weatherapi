import os
import requests
import json
import logging

API_KEY=os.getenv('API_KEY')
#API_KEY = "2d3d4d703c9c0492252efb75f02b5704"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

logging.basicConfig(level=logging.INFO, 
                    format='%(asctime)s - %(levelname)s - %(message)s'
                    )
logger=logging.getLogger(__name__)
def get_weather(city):
        params = {
            'q': city,
            'appid': API_KEY,
            'units': 'metric'
        }
    
        try:
          response = requests.get(BASE_URL, params=params)
          response.raise_for_status()
          data=response.json()
          weather_data = {

            "city": city,
            "overallweather": data['weather'][0]['description'],
            "avgtemp": data['main']['temp'],
            "mintemp": data['main']['temp_min'],
            "maxtemp": data['main']['temp_max'],
            "humidity": data['main']['humidity']

          }

          return weather_data
        except Exception as e:
          logger.error("An error occurred: %s", e)
