from neo4j import GraphDatabase
import os
from typing import List, Dict, Any


def get_driver():
    uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    user = os.getenv("NEO4J_USER", "neo4j")
    password = os.getenv("NEO4J_PASSWORD", "test")
    return GraphDatabase.driver(uri, auth=(user, password))


def top_ports_by_visits(limit: int = 10) -> List[Dict[str, Any]]:
    driver = get_driver()
    q = """
    MATCH (p:Port)<-[:VISITED]-(s:Ship)
    RETURN p.name AS port, count(DISTINCT s) AS ships
    ORDER BY ships DESC
    LIMIT $limit
    """
    with driver.session() as session:
        res = session.run(q, limit=limit)
        return [dict(r) for r in res]


def shortest_path_between_ports(port_a: str, port_b: str) -> Dict[str, Any]:
    driver = get_driver()
    q = """
    MATCH (a:Port {name:$a}),(b:Port {name:$b}), p = shortestPath((a)-[*..6]-(b))
    RETURN [n IN nodes(p) | labels(n)[0] + ':' + coalesce(n.name, n.mmsi)] AS nodes, length(p) AS length
    """
    with driver.session() as session:
        res = session.run(q, a=port_a, b=port_b)
        row = res.single()
        return dict(row) if row else {}


if __name__ == "__main__":
    print("Top ports by visits:")
    print(top_ports_by_visits(5))
    print("Shortest path example (if data present):")
    print(shortest_path_between_ports("Houston, TX", "Shanghai"))
