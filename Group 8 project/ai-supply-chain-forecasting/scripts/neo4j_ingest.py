from neo4j import GraphDatabase
import os
import csv


def get_neo4j_driver():
    uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    user = os.getenv("NEO4J_USER", "neo4j")
    password = os.getenv("NEO4J_PASSWORD", "test")
    return GraphDatabase.driver(uri, auth=(user, password))


def ingest_ship_visits(csv_path: str):
    """Read a CSV with columns ['mmsi','port','time'] and create nodes/relationships."""
    driver = get_neo4j_driver()
    with driver.session() as session:
        with open(csv_path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                session.run(
                    """
                    MERGE (s:Ship {mmsi: $mmsi})
                    MERGE (p:Port {name: $port})
                    MERGE (s)-[:VISITED {time: $time}]->(p)
                    """,
                    mmsi=row.get('mmsi'), port=row.get('port'), time=row.get('time')
                )


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python neo4j_ingest.py <visits.csv>")
        sys.exit(1)
    ingest_ship_visits(sys.argv[1])
