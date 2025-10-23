from pymongo import MongoClient
import os
import csv


def seed_mongo():
    uri = os.getenv("MONGO_CONNECTION_STRING", "mongodb://localhost:27017")
    client = MongoClient(uri)
    db = client["supply_chain"]
    coll = db["alerts"]
    coll.delete_many({})
    sample = [
        {"id": "ALERT-001", "risk_level": "High", "type": "Weather", "location": "Houston, TX", "summary": "High-risk weather detected.", "affected_ships_count": 120, "affected_ships": [{"mmsi":"212584000"}]},
        {"id": "ALERT-002", "risk_level": "Medium", "type": "News Event", "location": "Shanghai", "summary": "Port fee dispute reported.", "affected_ships_count": 85, "affected_ships": [{"mmsi":"210307000"}]},
        {"id": "ALERT-003", "risk_level": "Low", "type": "Operational", "location": "Singapore", "summary": "Minor delays.", "affected_ships_count": 12, "affected_ships": []}
    ]
    coll.insert_many(sample)
    print("Seeded MongoDB with sample alerts")


def write_sample_visits(csv_path="data/ship_visits.csv"):
    rows = [
        {"mmsi": "212584000", "port": "Houston, TX", "time": "2025-10-20T08:00:00Z"},
        {"mmsi": "210307000", "port": "Shanghai", "time": "2025-10-21T09:00:00Z"},
        {"mmsi": "255806370", "port": "Houston, TX", "time": "2025-10-22T10:00:00Z"},
        {"mmsi": "212584000", "port": "Singapore", "time": "2025-10-23T11:00:00Z"}
    ]
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)
    with open(csv_path, "w", newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=["mmsi", "port", "time"])
        writer.writeheader()
        for r in rows:
            writer.writerow(r)
    print(f"Wrote sample CSV to {csv_path}")


if __name__ == "__main__":
    seed_mongo()
    write_sample_visits()
