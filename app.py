import json
import streamlit as st
import pandas as pd
import folium
from folium.plugins import MarkerCluster
from streamlit_folium import st_folium
from groq import Groq

st.set_page_config(page_title="Pakistan Power System Hub", layout="wide")

@st.cache_data
def load_plants():
    with open("data/plants_ibr.json", "r", encoding="utf-8") as f:
        return pd.DataFrame(json.load(f))

df = load_plants()

st.title("Pakistan Power System & IBR Performance Hub")
st.caption("Interactive map of Solar PV, Wind, Nuclear, Co-Generation, BESS & Grid-Forming (GFM) assets")

# --- Top Filter Bar ---
col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    tech_filter = st.multiselect(
        "Filter by Technology",
        options=df["tech"].unique().tolist(),
        default=df["tech"].unique().tolist()
    )
with col2:
    ibr_only = st.checkbox("IBRs Only (Inverter-Based)", value=False)
with col3:
    gfm_only = st.checkbox("Grid-Forming (GFM) Only", value=False)

filtered = df[df["tech"].isin(tech_filter)]
if ibr_only:
    filtered = filtered[filtered["is_ibr"] == True]
if gfm_only:
    filtered = filtered[filtered["is_gfm"] == True]

# --- Interactive Folium Map Centered on Pakistan ---
m = folium.Map(location=[30.3753, 69.3451], zoom_start=5, tiles="CartoDB dark_matter")
cluster = MarkerCluster().add_to(m)

color_map = {
    "Solar PV": "orange",
    "Wind": "blue",
    "Nuclear": "purple",
    "Co-Generation": "green",
    "BESS / GFM": "red"
}

for _, row in filtered.iterrows():
    popup_html = f"""
    <b>{row['name']}</b><br>
    <b>Tech:</b> {row['tech']} ({row['capacity_mw']} MW)<br>
    <b>City:</b> {row['city']} — {row['locality']}<br>
    <b>Operator:</b> {row['operator']}<br>
    <b>IBR:</b> {'Yes' if row['is_ibr'] else 'No'} | <b>GFM:</b> {'Yes' if row['is_gfm'] else 'No'}
    """
    folium.Marker(
        location=[row["lat"], row["lon"]],
        popup=folium.Popup(popup_html, max_width=280),
        tooltip=f"{row['name']} ({row['capacity_mw']} MW)",
        icon=folium.Icon(color=color_map.get(row["tech"], "gray"), icon="bolt", prefix="fa")
    ).add_to(cluster)

st_folium(m, width="100%", height=550)

# --- Sidebar Groq AI Copilot ---
with st.sidebar:
    st.header("Ask Pakistan Grid AI")
    user_q = st.text_input("Ask about plants, IBRs, or cities:")
    if user_q and "GROQ_API_KEY" in st.secrets:
        client = Groq(api_key=st.secrets["GROQ_API_KEY"])
        context = filtered.to_json(orient="records")
        resp = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "system", "content": f"Answer strictly using this Pakistan power plant dataset: {context}"},
                {"role": "user", "content": user_q}
            ],
            max_tokens=500
        )
        st.write(resp.choices[0].message.content)
