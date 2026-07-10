import tkinter as tk
from tkinter import messagebox
import requests

# Replace with your API Key
API_KEY = "27c39096309916784e606dcac9dbd9cb"


def get_weather():
    city = city_entry.get()

    if city == "":
        messagebox.showerror("Error", "Please enter a city name.")
        return

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] != 200:
            messagebox.showerror("Error", "City not found!")
            return

        city_name = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        feels = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"].title()
        wind = data["wind"]["speed"]

        result = f"""
City : {city_name}, {country}

Temperature : {temp} °C

Feels Like : {feels} °C

Humidity : {humidity} %

Wind Speed : {wind} m/s

Condition : {weather}
"""

        result_label.config(text=result)

    except:
        messagebox.showerror("Error", "Unable to fetch weather data.")


root = tk.Tk()
root.title("Weather App")
root.geometry("450x450")
root.config(bg="#87CEEB")

title = tk.Label(
    root,
    text="🌤 Weather App",
    font=("Arial", 20, "bold"),
    bg="#87CEEB"
)
title.pack(pady=15)

city_entry = tk.Entry(
    root,
    width=25,
    font=("Arial", 14)
)
city_entry.pack(pady=10)

search_btn = tk.Button(
    root,
    text="Get Weather",
    font=("Arial", 12),
    bg="blue",
    fg="white",
    command=get_weather
)
search_btn.pack(pady=10)

result_label = tk.Label(
    root,
    text="Enter a city name",
    font=("Arial", 12),
    justify="left",
    bg="#87CEEB"
)
result_label.pack(pady=20)

root.mainloop()