from pymongo import MongoClient
import requests
import os
import json


def get_mongo_client():
    uri = os.getenv("MONGO_CONNECTION_STRING", "mongodb://localhost:27017")
    return MongoClient(uri, serverSelectionTimeoutMS=5000)


def ingest_from_url(url: str, db_name: str = "supply_chain", collection_name: str = "alerts"):
    """Fetch JSON data from a URL and insert into MongoDB collection.
    Expects the URL to return a JSON array or an object with a top-level list.
    """
    resp = requests.get(url, timeout=30)
    resp.raise_for_status()
    data = resp.json()

    if isinstance(data, dict):
        # try common keys
        if "items" in data:
            docs = data["items"]
        elif "data" in data:
            docs = data["data"]
        else:
            docs = [data]
    else:
        docs = data

    client = get_mongo_client()
    db = client[db_name]
    coll = db[collection_name]

    inserted = 0
    for doc in docs:
        # upsert by id if present
        if isinstance(doc, dict) and "id" in doc:
            coll.replace_one({"id": doc["id"]}, doc, upsert=True)
        else:
            coll.insert_one(doc)
        inserted += 1

    print(f"Inserted/updated ~{inserted} documents into {db_name}.{collection_name}")


if __name__ == "__main__":
    # Example usage: set MONGO_CONNECTION_STRING in env and call with URL
    import sys
    if len(sys.argv) < 2:
        print("Usage: python mongo_ingest.py <json_url>")
        sys.exit(1)
    ingest_from_url(sys.argv[1])
