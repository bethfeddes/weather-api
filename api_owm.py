import os
from abc_api_base import ABCBaseAPI
from datetime import datetime, timezone
 

class OWMApi(ABCBaseAPI):
    def __init__(self, city, measurement):
        ''' Initialize the OWMApi class with the city and measurement units.'''
        base_url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": f"{city},US",
            "appid": os.getenv("OWM_API_KEY"),
            "units": measurement
        }
        super().__init__(base_url, params)

    def call_api(self):
        ''' Call the API and return the JSON response as a Python dictionary.'''
        data = self.get_api()
        if data is None:
            raise ValueError(self.message)
        return {
            "city": data.get("name", "Unknown city"),
            "temperature": data.get("main", {}).get("temp", "No data"),
            "humidity": data.get("main", {}).get("humidity", "No data"),
            "wind_speed": data.get("wind", {}).get("speed", "No data"),
            "sunrise": datetime.fromtimestamp(data.get("sys", {}).get("sunrise"), tz=timezone.utc).astimezone().strftime("%H:%M:%S"),
            "sunset": datetime.fromtimestamp(data.get("sys", {}).get("sunset"), tz=timezone.utc).astimezone().strftime("%H:%M:%S")
        } 