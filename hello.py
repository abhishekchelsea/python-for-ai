print("Hello World!..")
import requests  # noqa: E402

response = requests.get("https://api.github.com")
print(response.status_code)


paragraph = """This is
a multi-line
string"""

len(paragraph)

messy ="  hello"
print(messy.strip())

price = "$19.99"
print(price.strip("$"))


for i in range(5):
    print(f"{i} hello")

for i in range(0,11,2):
    print(i)


fruits = ["apple", "banana", "orange"]
fruits[0]
fruits[-2]
fruits.append("Jack fruit")
fruits.insert(1,"Grape")
fruits.remove("Jack fruit")
del fruits[4]
fruits.pop()


person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}
person["name"]
person["licence"] = "True"


coordinates = 10, 20
type(coordinates)


scores = [85, 90, 85, 92, 90]
unique_scores = set(scores)



def greet(name):
    print(f"Good morning {name}")

name = input("Enter ur name")
greet(name)



def get_min_max(numbers):
    return min(numbers), max(numbers)

# Get both values
minimum, maximum = get_min_max([5, 2, 8, 1, 9])
print(f"Min: {minimum}, Max: {maximum}")  # Min: 1, Max: 9

# Or as a tuple
result = get_min_max([5, 2, 8, 1, 9])
print(result)  # (1, 9)



def get_greeting_print(name):
    print(f"Hello, {name}!")  # Just displays

def get_greeting_return(name):
    return f"Hello, {name}!"  # Gives back value

# Can't use print version's output
message = get_greeting_print("Alice")  # Prints but returns None
print(message)  # None

# Can use return version's output
message = get_greeting_return("Alice")  # Returns the string
print(message.casefold())  # HELLO, ALICE!



##API CALLING

import requests  # noqa: E402

# We need coordinates to get weather data
latitude = 48.85   # Paris latitude
longitude = 2.35   # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
data = response.json()

print(data)

temperature =  data['current']['temperature_2m']







import requests

def get_weather(latitude, longitude):
    response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
    data = response.json()
    return data['current']['temperature_2m']

# Get temperature for different cities
paris_temp = get_weather(48.85, 2.35)
london_temp = get_weather(51.50, -0.12)
tokyo_temp = get_weather(35.68, 139.69)

print(f"Paris: {paris_temp}°C")
print(f"London: {london_temp}°C")
print(f"Tokyo: {tokyo_temp}°C")




import requests

# Step 1: Get latitude & longitude from city name
def get_coordinates(city):
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
    response = requests.get(url)
    data = response.json()
    
    if "results" not in data:
        return None, None
    
    lat = data["results"][0]["latitude"]
    lon = data["results"][0]["longitude"]
    
    return lat, lon


# Step 2: Get temperature using lat & lon
def get_weather(latitude, longitude):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"
    response = requests.get(url)
    data = response.json()
    
    return data['current']['temperature_2m']


# Step 3: User input
city = input("Enter city name: ")

lat, lon = get_coordinates(city)

if lat is None:
    print("City not found ❌")
else:
    temp = get_weather(lat, lon)
    print(f"{city}: {temp}°C")