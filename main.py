

from api_owm import OWMApi
from dotenv import load_dotenv
from temp_scale import Scale

load_dotenv()

def main():
    
    print("-----------------------------------")
    print("Welcome to the US City Weather App!")
    print("-----------------------------------")

    # Prompt the user to select a temperature scale and return the corresponding API parameter.
    while True:
        scale_choice = input("Select a scale (M for metric (°C, m/s), I for imperial (°F, mph)): ").upper()
        try:
            scale = Scale(scale_choice)
            break
        except ValueError as e:
            print(e)

    # Prompt the user to enter a US city to view its current weather.
    while True:
        city = input("\nPlease enter a US city to view today's weather (Q to quit): ")

        # Exit program if user enters "Q"
        if city.upper() == "Q":
            print("Goodbye!")
            break

        api = OWMApi(city, scale.units)
        
        try:
            result = api.call_api()
            print(f" \n- Current weather in {result['city']} -")
            print(f"Temperature: {result['temperature']}°{scale.scale}")
            print(f"Humidity: {result['humidity']}%")
            wind_unit = "m/s" if scale.units == "metric" else "mph"
            print(f"Wind Speed: {result['wind_speed']} {wind_unit}")
            print(f"Sunrise: {result['sunrise']}")
            print(f"Sunset: {result['sunset']}")
        except ValueError as e:
            print(f"Error: {e}. Please check the city name and try again.")

    
if __name__ == "__main__":
    main()