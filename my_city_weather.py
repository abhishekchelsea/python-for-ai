import requests
from datetime import datetime, timedelta
import pandas as pd  # noqa: E402
import matplotlib.pyplot as plt
import os



def get_weather(city):
    today = datetime.now()
    week_ago = today - timedelta(days=7)

    start_date = week_ago.strftime("%Y-%m-%d")
    end_date = today.strftime("%Y-%m-%d")

    # Step 1: Get coordinates
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
    response = requests.get(geo_url)
    geo_data = response.json()

    if "results" not in geo_data:
        return "City not found ❌"

    lat = geo_data["results"][0]["latitude"]
    lon = geo_data["results"][0]["longitude"]

    # Step 2: Get weather
    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"
    response = requests.get(weather_url)
    weather_data = response.json()

    return weather_data


city = input("Enter city name: ")
data = get_weather(city)

print(data)

#______________________________________________________#

# Extract the daily data
daily_data = data['daily']

# Create a DataFrame
df = pd.DataFrame({
    'date': daily_data['time'],
    'max_temp': daily_data['temperature_2m_max'],
    'min_temp': daily_data['temperature_2m_min']
})

# Convert date strings to datetime
df['date'] = pd.to_datetime(df['date'])

print(df)


#_______________________________________________________$

# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['max_temp'], marker='o', label='Max Temp')
plt.plot(df['date'], df['min_temp'], marker='o', label='Min Temp')

# Add labels and title
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
# plt.title('Paris Weather - Past 7 Days')
plt.title(f'{city.title()} Weather - Past 7 Days')
plt.legend()

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()

# Save the plot
plt.savefig(f'weather_chart_{city}.png')
plt.show()

#________________________________________________#
# Create data folder if it doesn't exist
if not os.path.exists('data'):
    os.makedirs('data')

# Save to CSV
# df.to_csv('data/paris_weather.csv', index=False)
filename = f"data/{city.lower().replace(' ', '_')}_weather.csv"
df.to_csv(filename, index=False)

print(f"Data saved to {filename}")
#print("Data saved to data/paris_weather.csv")