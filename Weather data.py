import requests           # Used to make HTTP requests to the API
import datetime           # Used to get current date and time


# Function to fetch weather data from OpenWeatherMap
def fetch_weather(city: str, api_key: str) -> dict:
    try:
        # API URL with city, API key, and metric units
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        # Sending GET requesting to the API
        response = requests.get(url)

        # Converting response into JSON
        data = response.json()

        # Checking for the invalid city or API error
        if response.status_code != 200:
            print("Error fetching weather:", data.get("message", "Unknown error"))
            return None

        return data  # Return weather data if successful

    except requests.exceptions.RequestException:
        # Handles those network related errors
        print("Network error occurred.")
        return None


# Function to analyze all the weather data
def analyze_weather(weather_data: dict) -> str:
    # Extracting temperature, wind speed, and humidity
    temp = weather_data["main"]["temp"]
    wind = weather_data["wind"]["speed"]
    humidity = weather_data["main"]["humidity"]

    # Determining the temperature condition
    if temp <= 10:
        summary = "Cold (≤10°C)"
    elif 11 <= temp <= 24:
        summary = "Mild (11–24°C)"
    else:
        summary = "Hot (≥25°C)"

    # Adding warnings to users if conditions are met
    if wind > 10:
        summary += " | High wind alert!"
    if humidity > 80:
        summary += " | Humid conditions!"

    return summary


# Function to log weather data into a CSV file
def log_weather(city: str, filename: str):
    api_key = "YOUR_API_KEY_HERE"   # Replace with your actual API key

    # Fetching weather data
    weather = fetch_weather(city, api_key)

    # If data is not fetched, stop execution
    if weather is None:
        return

    # Extracting required values
    temp = weather["main"]["temp"]
    humidity = weather["main"]["humidity"]
    wind = weather["wind"]["speed"]

    # Analyzing weather conditions
    summary = analyze_weather(weather)

    # Getting current date and time
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Writing data to CSV file in append mode
    file = open(filename, "a")
    file.write(f"{now},{city},{temp},{humidity},{wind},{summary}\n")
    file.close()

    # Displaying success message
    print("Weather data saved successfully!")
    print("Summary:", summary)


# Main program execution
city_name = input("Enter city name: ")
log_weather(city_name, "weather_log.csv")
