import streamlit as st
from pymongo import MongoClient
import pandas as pd

st.set_page_config(page_title="Incident Logs", layout="wide")

with st.sidebar:
    if st.button("Logout"):
        st.session_state.clear()
        st.switch_page("Login.py")

if "role" not in st.session_state:
    st.warning("Please login to access this page.")
    st.stop()

st.title("Incident Logs")

MONGO_URI = "mongodb+srv://nshabnam2006:1pZuRuArGzbbNFOm@cluster0.oik5ct5.mongodb.net/"
client = MongoClient(MONGO_URI)
db = client["cat_operator_assistant"]
collection = db["incident_logs"]

all_logs = list(collection.find().sort("logged_at", -1))

proximity_logs = []
behavioral_logs = []

for inc in all_logs:
    machine_id = inc.get("machine_id") or inc.get("Machine ID") or "N/A"

    if inc.get("predicted_hazard") == "Yes" and "distance_to_operator" in inc:
        proximity_logs.append({
            "Machine ID": machine_id,
            "Timestamp": inc.get("timestamp", "N/A"),
            "Distance to Operator (m)": inc.get("distance_to_operator", "N/A"),
            "Distance to Machine (m)": inc.get("distance_to_machine", "N/A"),
            "Machine Status": inc.get("machine_status", "N/A")
        })

    if "Reason" in inc:
        behavioral_logs.append({
            "Machine ID": machine_id,
            "Timestamp": inc.get("timestamp", "N/A"),
            "Fuel Used (L)": inc.get("Fuel Used (L)", "N/A"),
            "Load Cycles": inc.get("Load Cycles", "N/A"),
            "Idling Time (min)": inc.get("Idling Time (min)", "N/A"),
            "Efficiency Score": inc.get("Efficiency Score", "N/A"),
            "Safety Score": inc.get("Safety Score", "N/A"),
            "Reason": inc.get("Reason", "N/A")
        })

if not proximity_logs and not behavioral_logs:
    st.info("No incidents logged yet.")
else:
    if proximity_logs:
        st.subheader("Proximity-Based Hazard Incidents")
        st.dataframe(pd.DataFrame(proximity_logs), use_container_width=True)

    if behavioral_logs:
        st.subheader("Unusual Behavioral Incidents")
        st.dataframe(pd.DataFrame(behavioral_logs), use_container_width=True)
