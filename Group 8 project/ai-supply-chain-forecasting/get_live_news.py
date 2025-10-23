import requests
import json
import os
from pymongo import MongoClient

# --- MongoDB Connection ---
# IMPORTANT: Replace with your actual MongoDB connection string
MONGO_CONNECTION_STRING = os.getenv("MONGO_CONNECTION_STRING")
client = MongoClient(MONGO_CONNECTION_STRING)
db = client.supply_chain_db # Select your database
news_collection = db.raw_news # Select your collection

def get_latest_news(api_key, keywords_list):
    """
    Fetches news articles from Event Registry using a complex query.
    This version uses a POST request and the 'query' parameter for OR logic.
    """
    api_url = "https://eventregistry.org/api/v1/article/getArticles"

    # Construct the complex query body for the POST request
    request_body = {
        "action": "getArticles",
        "query": {
            "$query": {
                "$or": [
                    {"keyword": keyword} for keyword in keywords_list
                ]
            }
        },
        "resultType": "articles",
        "articlesSortBy": "date",
        "articlesCount": 20, # How many articles to get
        "forceMaxDataTimeWindow": 31, # Limit to the last month
        "apiKey": api_key
    }

    try:
        print(f"Requesting live news with complex query: {keywords_list}...")
        
        # Make a POST request, sending the query in the JSON body
        response = requests.post(api_url, json=request_body)
        
        response.raise_for_status()
        news_data = response.json()

        print("✅ Success! Successfully fetched live news data.")
        return news_data

    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
        print(f"Server response: {response.text}")
        return None
    except Exception as err:
        print(f"❌ An error occurred: {err}")
        return None

def save_to_mongo(data):
    """Inserts the fetched news articles into the MongoDB collection."""
    if not data or not data.get("articles", {}).get("results"):
        print("No articles to save.")
        return
    
    articles_to_save = data["articles"]["results"]
    try:
        print(f"Saving {len(articles_to_save)} articles to MongoDB...")
        news_collection.insert_many(articles_to_save)
        print("✅ Successfully saved articles to MongoDB.")
    except Exception as e:
        print(f"❌ Error saving to MongoDB: {e}")

# --- Main execution part ---
if __name__ == "__main__":
        MY_NEWS_API_KEY = os.getenv("NEWS_API_KEY")
    SEARCH_KEYWORDS = ["shipping", "maritime", "port"]
    
    articles_data = get_latest_news(MY_NEWS_API_KEY, SEARCH_KEYWORDS)
    
    if articles_data:
        save_to_mongo(articles_data)