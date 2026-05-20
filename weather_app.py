import requests # type: ignore 

API_KEY = 'd80f4efaceb02c679892fb88589a5784'
BASE_URL = 'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'

def get_weather(city):
    """This function gets the weather for a given city"""
    params = {
        "q": city,  # the city name user enters
        "appid": API_KEY,
        "units": "metric"
    }
    response = requests.get(BASE_URL, params=params)  # send request to get weather info
    if response.status_code == 200:  # if the request was successful
        data = response.json()  # convert the response to python dictionary format
        temp = data["main"]["temp"]  # Extract the temperature
        weather = data["weather"][0]["description"]  # Extract the weather description
        print(f"Weather in {city}: {weather.capitalize()}, {temp}°C")  # display result
    else:
        print('City not found. Please try again.')  # Error handled if city doesn't exist

# Ask the user for a city name
city_name = input("Enter city name: ")