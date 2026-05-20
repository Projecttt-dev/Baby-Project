import tkinter as tk
from tkinter import messagebox

import requests


# functions to fetch weather data

def get_weather():
    city = city_entry.get().strip()
    if not city:
        messagebox.showwarning('Input required', 'Please enter a city name.')
        return

    api_key = 'd80f4efaceb02c679892fb88589a5784'
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'

    try:
        response = requests.get(url)
        data = response.json()

        if data.get('cod') != 200:
            messagebox.showerror('Error', f'City not found: {city}')
            return

        weather = data['weather'][0]['description'].capitalize()
        temp = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']

        result_label.config(
            text=f'Weather: {weather}\nTemperature: {temp}°C\nHumidity: {humidity}%\nWind speed: {wind_speed} m/s'
        )
    except requests.RequestException:
        messagebox.showerror('Error', 'Failed to fetch weather data. Check your internet connection.')
    except Exception:
        messagebox.showerror('Error', 'Unexpected error while fetching weather data.')


# create the main window
root = tk.Tk()
root.title('Project weather app')
root.geometry('350x250')
root.resizable(False, False)

# city input field
tk.Label(root, text='Enter city:', font=('Arial', 12)).pack(pady=5)
city_entry = tk.Entry(root, font=('Arial', 12), width=25)
city_entry.pack(pady=5)

# get weather button
get_weather_btn = tk.Button(root, text='Get weather', font=('Arial', 12), command=get_weather)
get_weather_btn.pack(pady=10)

# weather result label
result_label = tk.Label(root, text='', font=('Arial', 12), justify='center')
result_label.pack(pady=10)

# run app
root.mainloop()


