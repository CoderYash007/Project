import requests
import json
import os
from pymongo import MongoClient

# --- MongoDB Connection ---
MONGO_CONNECTION_STRING = os.getenv("MONGO_CONNECTION_STRING")
client = MongoClient(MONGO_CONNECTION_STRING)
db = client.supply_chain_db # Select your database
weather_collection = db.raw_weather # Select your collection

def get_weather_forecast(api_key, location):
    """
    Fetches the live 15-day weather forecast for a specific location.
    """
    # This is the base URL for the Visual Crossing weather API
    base_url = "https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/"

    # Construct the full URL with your location and API key
    full_url = f"{base_url}{location}?unitGroup=us&key={api_key}&contentType=json"

    try:
        print(f"Requesting live weather data for {location}...")
        response = requests.get(full_url)

        # This will raise an error if the request failed (e.g., bad API key, invalid location)
        response.raise_for_status()

        # Convert the JSON response text into a Python dictionary
        weather_data = response.json()

        print("✅ Success! Successfully fetched live weather data.")

        return weather_data

    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
        print(f"Response from server: {response.text}") # Show error details
        return None
    except Exception as err:
        print(f"❌ An error occurred: {err}")
        return None

def save_weather_to_mongo(weather_data, location):
    """Saves weather forecast data to MongoDB."""
    if not weather_data:
        print("No weather data to save.")
        return
    
    try:
        # Add location and timestamp to the data
        weather_data['location'] = location
        weather_data['timestamp'] = json.dumps(weather_data.get('currentConditions', {}).get('datetimeEpoch', ''))
        
        print(f"Saving weather data for {location} to MongoDB...")
        weather_collection.insert_one(weather_data)
        print("✅ Successfully saved weather data to MongoDB.")
    except Exception as e:
        print(f"❌ Error saving weather data to MongoDB: {e}")

# --- Main execution part of the script ---
if __name__ == "__main__":
    # Your personal API key
    MY_API_KEY = os.getenv("WEATHER_API_KEY")
    
    # We use a major port city as an example for the live test
    TARGET_LOCATION = "Houston,TX"

    forecast = get_weather_forecast(MY_API_KEY, TARGET_LOCATION)
    
    if forecast:
        save_weather_to_mongo(forecast, TARGET_LOCATION)
