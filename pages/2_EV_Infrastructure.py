import json
import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

st.set_page_config(page_title="Pakistan EV Infrastructure", layout="wide")
st.title("Pakistan EV Charging Stations & Corridors")

with open("data/ev_stations.json", "r", encoding="utf-8") as f:
    stations = json.load(f)

if not stations:
    st.info("No EV stations added yet. Add station entries to `data/ev_stations.json` to display pins on the map.")
else:
    df = pd.DataFrame(stations)
    m = folium.Map(location=[30.3753, 69.3451], zoom_start=5, tiles="CartoDB dark_matter")
    for _, row in df.iterrows():
        folium.Marker(
            location=[row["lat"], row["lon"]],
            popup=f"<b>{row['name']}</b><br>{row['city']} — {row['charger_type']}",
            tooltip=row["name"]
        ).add_to(m)
    st_folium(m, width="100%", height=500)
