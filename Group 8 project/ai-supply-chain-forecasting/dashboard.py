import streamlit as st
import pandas as pd
import datetime
import os
from pymongo import MongoClient

# --- Page Configuration ---
st.set_page_config(
    page_title="AI Supply Chain Mission Control",
    page_icon="🛰️",
    layout="wide"
)

def get_live_ai_analysis():
    """Fetches data from MongoDB if available; otherwise returns simulated data.

    MongoDB connection string should be provided via the `MONGO_CONNECTION_STRING`
    environment variable (e.g. mongodb://localhost:27017). If the connection
    fails or no documents are present, the function falls back to simulated data
    that the original dashboard used.
    """
    mongo_uri = os.getenv("MONGO_CONNECTION_STRING")
    if mongo_uri:
        try:
            client = MongoClient(mongo_uri, serverSelectionTimeoutMS=2000)
            db = client.get_database("supply_chain")
            coll = db.get_collection("alerts")
            docs = list(coll.find({}, {"_id": 0}))
            if docs:
                # Build affected_ships mapping if present in documents
                affected = {}
                for d in docs:
                    affected[d.get("id")] = d.get("affected_ships", [])
                return docs, affected
        except Exception as e:
            st.warning(f"Could not connect to MongoDB: {e}")

    # Fallback simulated data
    alerts = [
        {"id": "ALERT-001", "risk_level": "High", "type": "Weather", "location": "Houston, TX", "summary": "High-risk weather detected for 3 consecutive days.", "affected_ships_count": 4121},
        {"id": "ALERT-002", "risk_level": "Medium", "type": "News Event", "location": "Shanghai", "summary": "News reports indicate potential for international port fee disputes.", "affected_ships_count": 8500}
    ]
    affected_ships = {
        "ALERT-001": [
            {"mmsi": "212584000", "type": "Cargo Ship", "size": "99m x 13m", "status": "Moored"},
            {"mmsi": "210307000", "type": "Cargo Ship", "size": "90m x 16m", "status": "Moored"},
            {"mmsi": "255806370", "type": "Large Cargo Ship", "size": "141m x 23m", "status": "At Anchor"}
        ],
        "ALERT-002": []
    }
    return alerts, affected_ships

# --- Main Dashboard UI ---

st.title("🛰️ AI Supply Chain Mission Control")

alerts, affected_ships = get_live_ai_analysis()
alerts_df = pd.DataFrame(alerts)

# ... (Key Metrics Overview remains the same) ...
st.header("📈 Mission Overview")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Active Alerts", len(alerts_df))
col2.metric("High-Risk Events", len(alerts_df[alerts_df['risk_level'] == 'High']))
col3.metric("Total Ships Monitored", "358,351")
col4.metric("AI Agents Online", "4")
st.divider()

st.header("🚨 Active Disruption Alerts")

sorted_alerts = alerts_df.sort_values('risk_level', key=lambda x: x.map({"High": 0, "Medium": 1, "Low": 2}))

for index, alert in sorted_alerts.iterrows():
    alert_type = alert.get('type', 'Event') if hasattr(alert, 'get') else alert['type']
    alert_location = alert.get('location', 'Unknown') if hasattr(alert, 'get') else alert['location']
    summary = alert.get('summary', '') if hasattr(alert, 'get') else alert['summary']
    with st.expander(f"**{alert['risk_level']} Risk: {alert_type} at {alert_location}** | {summary}", expanded=alert['risk_level'] == 'High'):
        st.subheader(f"📍 Analysis for Port of {alert_location}")
        st.warning(f"**Total Ships Potentially Affected:** {alert.get('affected_ships_count', 0)}", icon="🚢")
        
        st.subheader("Affected Vessel IDs (MMSI)")
        ships_for_alert = affected_ships.get(alert['id'], [])
        if not ships_for_alert:
            st.write("No specific vessels identified for this event yet.")
        else:
            # Display ship IDs in a clean list. Handle dicts or plain mmsi strings.
            def format_ship(ship):
                if isinstance(ship, dict):
                    mmsi = ship.get('mmsi') or ship.get('MMSI') or 'unknown'
                    stype = ship.get('type') or ship.get('vessel_type') or 'Unknown'
                    status = ship.get('status') or 'Unknown'
                    size = ship.get('size')
                    size_str = f", Size: {size}" if size else ""
                    return f"- `{mmsi}` ({stype}, Status: {status}{size_str})"
                else:
                    # assume it's a string or number representing MMSI
                    return f"- `{ship}`"

            ship_info = [format_ship(ship) for ship in ships_for_alert]
            st.markdown("\n".join(ship_info))
        
        # Add some additional information
        if alert['risk_level'] == 'High':
            st.error("🚨 IMMEDIATE ACTION REQUIRED: Contact affected vessels immediately.")
        elif alert['risk_level'] == 'Medium':
            st.warning("⚠️ MONITORING: Keep close watch on this situation.")
        else:
            st.info("ℹ️ LOW RISK: Continue normal operations with monitoring.")


# --- Additional analytics if Mongo available ---
def show_mongo_analytics():
    mongo_uri = os.getenv("MONGO_CONNECTION_STRING")
    if not mongo_uri:
        return
    try:
        client = MongoClient(mongo_uri, serverSelectionTimeoutMS=2000)
        db = client.get_database("supply_chain")
        coll = db.get_collection("alerts")
        # Top ports
        pipeline = [
            {"$group": {"_id": "$location", "total_affected": {"$sum": {"$ifNull": ["$affected_ships_count", 0]}}, "count": {"$sum": 1}}},
            {"$sort": {"total_affected": -1}},
            {"$limit": 10}
        ]
        top_ports = list(coll.aggregate(pipeline))
        if top_ports:
            st.subheader("Top ports by affected ships")
            tp_df = pd.DataFrame([{"port": r["_id"], "total_affected": r["total_affected"]} for r in top_ports])
            st.table(tp_df)
            try:
                import altair as alt
                chart = alt.Chart(tp_df).mark_bar().encode(x=alt.X('port:N', sort='-y'), y='total_affected:Q')
                st.altair_chart(chart, use_container_width=True)
            except Exception:
                pass

        # Risk counts
        pipeline2 = [{"$group": {"_id": "$risk_level", "count": {"$sum": 1}}}, {"$sort": {"count": -1}}]
        rc = list(coll.aggregate(pipeline2))
        if rc:
            st.subheader("Alerts by risk level")
            rc_df = pd.DataFrame([{"risk_level": r["_id"], "count": r["count"]} for r in rc])
            st.table(rc_df)
    except Exception as e:
        st.info(f"Mongo analytics not available: {e}")


# Show analytics panel if possible
show_mongo_analytics()
