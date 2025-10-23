from pymongo import MongoClient
import os
from typing import List, Dict


def get_client():
    uri = os.getenv("MONGO_CONNECTION_STRING", "mongodb://localhost:27017")
    return MongoClient(uri, serverSelectionTimeoutMS=5000)


def top_ports(limit: int = 10) -> List[Dict]:
    """Return top ports by summed affected_ships_count."""
    client = get_client()
    db = client.get_database("supply_chain")
    coll = db.get_collection("alerts")

    pipeline = [
        {"$group": {"_id": "$location", "total_affected": {"$sum": {"$ifNull": ["$affected_ships_count", 0]}}, "count": {"$sum": 1}}},
        {"$sort": {"total_affected": -1}},
        {"$limit": limit}
    ]

    return list(coll.aggregate(pipeline))


def risk_counts() -> Dict:
    """Return counts grouped by risk_level."""
    client = get_client()
    db = client.get_database("supply_chain")
    coll = db.get_collection("alerts")

    pipeline = [
        {"$group": {"_id": "$risk_level", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}}
    ]

    rows = list(coll.aggregate(pipeline))
    return {r["_id"]: r["count"] for r in rows}


if __name__ == "__main__":
    print("Top ports:")
    for r in top_ports(10):
        print(r)
    print("Risk counts:")
    print(risk_counts())
