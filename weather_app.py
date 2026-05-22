import requests

while True:

    city = input("\nEnter city name (or type exit): ")

    if city.lower() == "exit":
        print("Program closed")
        break

    url = f"https://wttr.in/{city}?format=j1"

    try:

        response = requests.get(url)

        data = response.json()

        current = data["current_condition"][0]

        temperature = current["temp_C"]
        humidity = current["humidity"]
        weather = current["weatherDesc"][0]["value"]
        wind_speed = current["windspeedKmph"]

        print("\n====== WEATHER DETAILS ======")
        print(f"City: {city}")
        print(f"Temperature: {temperature}°C")
        print(f"Humidity: {humidity}%")
        print(f"Weather: {weather}")
        print(f"Wind Speed: {wind_speed} km/h")

    except Exception as e:
        print("\n❌ Error occurred:", e)