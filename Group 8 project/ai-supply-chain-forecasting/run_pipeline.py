# run_pipeline.py

# Import the functions from your existing scripts
from get_live_news import get_latest_news, save_to_mongo as save_news
from get_live_weather import get_weather_forecast, save_weather_to_mongo as save_weather
from load_ships_to_snowflake import load_csv_to_snowflake

# --- Credentials and Configuration ---
# Load from environment variables
import os
from dotenv import load_dotenv
load_dotenv()

MONGO_CONNECTION_STRING = os.getenv("MONGO_CONNECTION_STRING")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

# --- Main Pipeline Logic ---
def run_full_pipeline():
    """
    Executes the entire data ingestion pipeline step-by-step.
    """
    print("--- STARTING DATA PIPELINE ---")

    # 1. Load static ship data into Snowflake (can be commented out after first run)
    print("\n[Step 1/3] Loading ship data into Snowflake...")
    try:
        load_csv_to_snowflake("ais_data.csv", "RAW_SHIP_DATA")
        print("✅ Ship data loaded successfully")
    except Exception as e:
        print(f"❌ Error loading ship data: {e}")

    # 2. Fetch live news and load into MongoDB
    print("\n[Step 2/3] Fetching live news data...")
    try:
        news_keywords = ["shipping", "maritime", "port", "strike", "delay"]
        news_data = get_latest_news(NEWS_API_KEY, news_keywords)
        if news_data:
            save_news(news_data)
            print("✅ News data saved successfully")
        else:
            print("⚠️ No news data retrieved")
    except Exception as e:
        print(f"❌ Error fetching news data: {e}")

    # 3. Fetch live weather for key ports and load into MongoDB
    print("\n[Step 3/3] Fetching live weather forecasts...")
    port_locations = ["Houston,TX", "Long Beach,CA", "Shanghai", "Singapore"]
    weather_success_count = 0
    
    for location in port_locations:
        try:
            print(f"  Fetching weather for {location}...")
            weather_data = get_weather_forecast(WEATHER_API_KEY, location)
            if weather_data:
                save_weather(weather_data, location)
                weather_success_count += 1
                print(f"  ✅ Weather data saved for {location}")
            else:
                print(f"  ⚠️ No weather data for {location}")
        except Exception as e:
            print(f"  ❌ Error fetching weather for {location}: {e}")
    
    print(f"\n--- DATA PIPELINE COMPLETE ---")
    print(f"📊 Summary:")
    print(f"  - Ship data: Loaded to Snowflake")
    print(f"  - News data: {'✅ Retrieved' if news_data else '❌ Failed'}")
    print(f"  - Weather data: {weather_success_count}/{len(port_locations)} locations successful")

if __name__ == "__main__":
    run_full_pipeline()
