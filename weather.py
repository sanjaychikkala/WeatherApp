import requests

API_KEY = "ac5ae9dff8d80e52231b96a3026eaea3"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather?"

city = input("Enter city name: ")

url = BASE_URL + "q=" + city + "&appid=" + API_KEY + "&units=metric"
response = requests.get(url)
data = response.json()

if data["cod"] != "404":
    main = data["main"]
    weather = data["weather"][0]

    print(f"\nWeather in {city}:")
    print(f"Temperature: {main['temp']}°C")
    print(f"Humidity: {main['humidity']}%")
    print(f"Pressure: {main['pressure']} hPa")
    print(f"Description: {weather['description']}")
else:
    print("City not found!")
