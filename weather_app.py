from datetime import datetime, timedelta
import requests

print("========================================")
print("WELCOME ")
print("LIVE WEATHER & TIME CHECKER")
print("========================================")

city = input("Enter required city name: ").strip()
url = "https://wttr.in" + "/" + city + "?format=j1"
try:
    response = requests.get(url, timeout=10)
    data = response.json()
    current = data["current_condition"][0]
    temp = current["temp_C"]
    feels_like = current["FeelsLikeC"]
    condition = current["weatherDesc"][0]["value"]
    humidity = current["humidity"]
    wind = current["windspeedKmph"]
    utc_text = current.get("observation_time","")
    if utc_text:
        utc_time = datetime.strptime(utc_text, "%I:%M %p")
        ist_time = (utc_time + timedelta(hours=5, minutes=30)).strftime("%I:%M %p")
    else:
        ist_time="Not available"
    print("\nCity:", city)
    print("Observation Time:",ist_time)
    print("Temperature:", temp, "C (Feels like:", feels_like, "C)")
    print("Condition:", condition)
    print("Humidity:", humidity, "%")
    print("Wind Speed:", wind, "km/h")
except Exception as e:
    print("Error details:",e)
