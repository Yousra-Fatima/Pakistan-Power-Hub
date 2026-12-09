import json
import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

st.set_page_config(page_title="Pakistan Blackouts & Grid Events", layout="wide")
st.title("Pakistan Major Blackouts & Grid Disturbances")

with open("data/blackouts.json", "r", encoding="utf-8") as f:
    events = json.load(f)

if not events:
    st.info("No blackout records added yet. Add entries to `data/blackouts.json` to map events and view details.")
else:
    df = pd.DataFrame(events)
    m = folium.Map(location=[30.3753, 69.3451], zoom_start=5, tiles="CartoDB dark_matter")
    for _, row in df.iterrows():
        folium.CircleMarker(
            location=[row["lat"], row["lon"]],
            radius=10,
            color="red",
            fill=True,
            popup=f"<b>{row['date']}</b><br>{row['summary']}",
            tooltip=row["date"]
        ).add_to(m)
    st_folium(m, width="100%", height=500)
    st.dataframe(df, use_container_width=True)
