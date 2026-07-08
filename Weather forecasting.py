import tkinter as tk
import requests
import time

def getWeather(canvas):
    city = textfeild.get()
    api = "https://api.openweathermap.org/data/2.5/weather?q=" + city + "&appid=96d479e38319848ed4753d5a8bd444fe"
    json_data = requests.get(api).json()
    condition = json_data['weather'][0]['main']
    temp = int(json_data['main']['temp'] - 273.15)
    min_temp = int(json_data['main']['temp_min'] - 273.15)
    max_temp = int(json_data['main']['temp_max'] - 273.15)
    pressure = json_data['main']['pressure']
    humidity = json_data['main']['humidity']
    wind = json_data['wind']['speed']
    sunrise = time.strftime("%I:%M:%S", time.gmtime(json_data['sys']['sunrise'] - 21600))
    sunset = time.strftime("%I:%M:%S", time.gmtime(json_data['sys']['sunset'] - 21600))

    final_info = condition + "\n" + str(temp) + "°C"
    final_data = "\n" + "Min Temp: " + str(min_temp) + "\n" + "Max Temp: " + str(max_temp) + "\n" + "Pressure: " + str(pressure) + "\n" + "Humidity: " + str(humidity) + "\n" + "Wind Speed: " + str(wind) + "\n" + "Sunrise: " + sunrise + "\n" + "Sunset: " + sunset
    label1.config(text=final_info)
    labell2.config(text=final_data)
                         
canvas = tk.Tk()
canvas.geometry("600x500")
canvas.title("Weather Forecast App")

f = ("poppins", 15, "bold")
t = ("poppins", 35, "bold")

textfeild = tk.Entry(canvas, font=f)
textfeild.pack(pady=20)
textfeild.focus()
textfeild.bind('<Return>', getWeather)

label1 = tk.Label(canvas, font=t)
label1.pack(pady=20)
labell2 = tk.Label(canvas, font=f)
labell2.pack()
canvas.mainloop()