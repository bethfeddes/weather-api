# Console Weather App
A console-based application that returns the current weather of a given US city using the OpenWeatherMap API. Allows user to choose the units of measurement (imperial or metric).

## Features
The application returns the following information current to the city the user chose:
- Temperature in Celcius or Fahrenheit
- Humidity percentage
- Wind speed in m/s or mph
- Sunrise and sunset times (local time)
  
## Requirements
- Python 3.8 or higher
- Anaconda or pip
- requests
- python-dotenv
  
## Installation
1. Clone the repository
2. Install the requests and python-dotenv modules:  
&emsp; **Command in terminal: pip install requests python-dotenv**

## API Key Setup
This application requires an API key from OpenWeatherMap.  
**1. Get your API key**  
&emsp; Go to https://home.openweathermap.org/users/sign_up, create an account  
&emsp; After signing in, go to: https://home.openweathermap.org/api_keys  
&emsp; Copy your API key  
**2. Create a .env file**  
&emsp; In the root of the project folder, create a file named .env and add the following line:  
&emsp; &emsp; OWM_API_KEY=your_api_key  
&emsp; Replace your_api_key with the key you copied from OpenWeatherMap.  
&emsp; Never share the file containg your API key publicly.

## How to Run
Navigate to the project folder and run:  
&emsp; python main.py

## Notes
- Temperature accuracy may vary slightly.
- Sunrise and sunset times are displayed in your local system timezone.
