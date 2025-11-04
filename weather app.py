from tkinter import *
import requests

def data_get():
    city = city_name.get()
    api_key = "6218587373d4f25134091c5f13650bfa"  
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    data = requests.get(url).json()

    if data.get('cod') != 200:
        wb_label1.config(text="City not found")
        temp_label1.config(text="")
        per_label1.config(text="")
    else:
        wb_label1.config(text=data['weather'][0]['description'])
        temp_label1.config(text=f"{data['main']['temp']} °C")
        per_label1.config(text=f"{data['main']['pressure']} hPa")

win = Tk()
win.title("Weather App using Python and API")
win.config(bg="skyblue")
win.geometry("500x570")

name_label = Label(win, text="Weather App", font=("Times New Roman", 30, "bold"), bg="skyblue")
name_label.place(x=25, y=50, height=50, width=450)

city_name = StringVar()
city_entry = Entry(win, textvariable=city_name, width=25, font=("Arial", 14, "bold"))
city_entry.place(x=100, y=120, height=40, width=300)

button = Button(win, text="Get Weather", font=("Arial", 15, "bold"), bg="lightgreen", command=data_get)
button.place(x=180, y=180, height=50, width=150)

wb_label1 = Label(win, text="", font=("Arial", 15), bg="skyblue")
wb_label1.place(x=100, y=260, height=30, width=300)

temp_label1 = Label(win, text="", font=("Arial", 15), bg="skyblue")
temp_label1.place(x=100, y=320, height=30, width=300)

per_label1 = Label(win, text="", font=("Arial", 15), bg="skyblue")
per_label1.place(x=100, y=380, height=30, width=300)

win.mainloop()
