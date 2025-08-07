import requests
import tkinter



apiKey = "52cd0f0cd4220bcfb0fae874c37a157f"



def get_weather():
    city_name = city_entry.get()
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={apiKey}"
    response = requests.get(url)
    data = response.json()
    if response.status_code == 200:
        temp_ = data["main"]["temp"]
        humi_ = data["main"]["humidity"]
        wind_ = data["wind"]["speed"]
        pressure_ = data["main"]["pressure"]
        Sky = data["weather"][0]["description"]
        result_label.config(text=f"Temperature: {temp_ - 273.15}°C\nHumidity: {humi_}\nWind: {wind_}\nPressure: {pressure_}\nSky: {Sky} ")
        result_label.config(font=("San Francisco", 14, "bold"),bg=weather_app["bg"])
        result_label.place(x=120,y=190)






weather_app = tkinter.Tk()
weather_app.title("Quick WeatherApp")
weather_app.minsize(width=500,height=650)
weather_app.configure(bg="turquoise2")

city_label = tkinter.Label(text="Enter City Name:  ",font=("San Francisco", 14, "bold"),fg="white",bg=weather_app["bg"])
city_label.place(x=200,y=55)

city_entry = tkinter.Entry()
city_entry.config(width=10,bg=weather_app["bg"])
city_entry.place(x=207,y=80)

city_button = tkinter.Button(text="Get Weather Data",font=("San Francisco", 11, "bold"),bg=weather_app["bg"],highlightthickness=0,borderwidth=0,command=get_weather)
city_button.config()
city_button.place(x=190,y=120)

result_label = tkinter.Label(weather_app,text="")
result_label.pack()


weather_app.mainloop()













