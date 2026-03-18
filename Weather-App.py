import requests

API_KEY = "75b8f69631c8a1f4868b57b408311516"

city = input("Enter city: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city},IN&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

if data["cod"] != 200:
    print("❌ City not found")
else:
    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    condition = data["weather"][0]["description"]

    print(f"\nWeather in {city}")
    print(f"Temperature: {temp}°C")
    print(f"Condition: {condition}")
    print(f"Humidity: {humidity}%")