import streamlit as st
import folium
from streamlit_folium import st_folium

st.set_page_config(page_title="Pakistan Grid Operators", layout="wide")
st.title("Pakistan System & Distribution Operators")
st.write("Overview of transmission, distribution, and utility operators across Pakistan.")

operators = [
    {
        "Operator": "NTDC / System Operator (NGC)",
        "Role": "High-voltage transmission (500 kV / 220 kV) & system operation",
        "Coverage": "National (interconnected with K-Electric at KKI, NKI, KDA-33 & Dhabeji)"
    },
    {
        "Operator": "K-Electric",
        "Role": "Vertically integrated generation, transmission & distribution",
        "Coverage": "Karachi Division, Dhabeji & Gharo (Thatta), and Hub, Vinder, Uthal & Bela (Lasbela)"
    },
    {
        "Operator": "LESCO / IESCO / MEPCO / FESCO / GEPCO",
        "Role": "Distribution Companies (DISCOs)",
        "Coverage": "Punjab & Islamabad Capital Territory"
    },
    {
        "Operator": "PESCO / TESCO",
        "Role": "Distribution Companies (DISCOs)",
        "Coverage": "Khyber Pakhtunkhwa & merged tribal districts"
    },
    {
        "Operator": "HESCO / SEPCO",
        "Role": "Distribution Companies (DISCOs)",
        "Coverage": "Sindh (outside K-Electric service territory)"
    },
    {
        "Operator": "QESCO",
        "Role": "Distribution Company (DISCO)",
        "Coverage": "Balochistan (outside Hub, Vinder, Uthal & Bela covered by K-Electric)"
    }
]

st.dataframe(operators, use_container_width=True)

st.divider()
st.subheader("National Distribution Coverage & K-Electric Grid Infrastructure Map")
st.caption("Toggle DISCO zones, NTDC–KE 500/220 kV interconnections, and major K-Electric 220/132 kV grid stations using the top-right layer control.")

pakistan_discos_geojson = {
    "type": "FeatureCollection",
    "features": [
        {
            "type": "Feature",
            "properties": {
                "code": "K-Electric",
                "name": "K-Electric Limited (KE)",
                "province": "Sindh & Balochistan",
                "coverage": "Karachi Division, Dhabeji, Gharo, Hub, Vinder, Uthal, Bela",
                "color": "#ff6600"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [66.65, 24.83], [66.98, 24.78], [67.25, 24.72], [67.62, 24.72],
                    [67.62, 24.85], [67.48, 25.05], [67.32, 25.32], [66.95, 25.25],
                    [66.75, 25.75], [66.65, 26.25], [66.38, 26.30], [66.25, 26.15],
                    [66.45, 25.65], [66.60, 25.10], [66.65, 24.83]
                ]]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "HESCO",
                "name": "Hyderabad Electric Supply Company (HESCO)",
                "province": "Lower & Central Sindh",
                "coverage": "Hyderabad, Thatta (excl. Dhabeji/Gharo), Badin, Jamshoro, Mirpurkhas, Tharparkar, Umerkot, Shaheed Benazirabad, Sanghar",
                "color": "#2b8cbe"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [67.25, 24.72], [67.45, 23.95], [68.80, 24.15], [71.05, 24.35],
                    [70.95, 25.85], [69.40, 26.55], [68.25, 26.65], [67.45, 26.20],
                    [67.32, 25.32], [67.48, 25.05], [67.62, 24.85], [67.62, 24.72],
                    [67.25, 24.72]
                ]]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "SEPCO",
                "name": "Sukkur Electric Power Company (SEPCO)",
                "province": "Upper Sindh",
                "coverage": "Sukkur, Larkana, Khairpur, Dadu, Naushahro Feroze, Jacobabad, Shikarpur, Ghotki, Kashmore, Qambar Shahdadkot",
                "color": "#08519c"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [67.45, 26.20], [68.25, 26.65], [69.40, 26.55], [70.25, 27.65],
                    [69.75, 28.45], [68.10, 28.45], [67.25, 27.85], [67.20, 26.85],
                    [67.45, 26.20]
                ]]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "QESCO",
                "name": "Quetta Electric Supply Company (QESCO)",
                "province": "Balochistan",
                "coverage": "Quetta, Gwadar, Turbat, Khuzdar, Sibi, Zhob, Loralai, Chaman, Mastung (excl. KE Lasbela corridor)",
                "color": "#8c6d31"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [61.55, 25.15], [66.60, 25.10], [66.45, 25.65], [66.25, 26.15],
                    [66.38, 26.30], [66.65, 26.25], [66.75, 25.75], [66.95, 25.25],
                    [67.32, 25.32], [67.20, 26.85], [67.25, 27.85], [68.10, 28.45],
                    [69.75, 28.45], [70.15, 31.35], [69.30, 32.00], [66.35, 31.20],
                    [66.15, 29.85], [62.50, 29.40], [60.90, 29.10], [61.55, 25.15]
                ]]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "MEPCO",
                "name": "Multan Electric Power Company (MEPCO)",
                "province": "Southern Punjab",
                "coverage": "Multan, Bahawalpur, Dera Ghazi Khan, Rahim Yar Khan, Sahiwal, Vehari, Khanewal, Muzaffargarh, Pakpattan, Rajanpur",
                "color": "#31a354"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [69.75, 28.45], [70.25, 27.65], [72.10, 28.15], [73.95, 29.85],
                    [73.55, 30.85], [72.15, 30.80], [71.15, 30.65], [70.15, 31.35],
                    [69.75, 28.45]
                ]]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "FESCO",
                "name": "Faisalabad Electric Supply Company (FESCO)",
                "province": "Central & Western Punjab",
                "coverage": "Faisalabad, Sargodha, Jhang, Mianwali, Toba Tek Singh, Chiniot, Khushab, Bhakkar",
                "color": "#74c476"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [71.15, 30.65], [72.15, 30.80], [73.45, 31.15], [73.35, 32.25],
                    [72.15, 32.65], [71.25, 32.95], [70.95, 31.85], [71.15, 30.65]
                ]]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "LESCO",
                "name": "Lahore Electric Supply Company (LESCO)",
                "province": "Central-East Punjab",
                "coverage": "Lahore, Kasur, Okara, Sheikhupura, Nankana Sahib",
                "color": "#006d2c"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [73.55, 30.85], [74.65, 31.10], [74.60, 31.95], [73.65, 32.05],
                    [73.45, 31.15], [73.55, 30.85]
                ]]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "GEPCO",
                "name": "Gujranwala Electric Power Company (GEPCO)",
                "province": "North-East Punjab",
                "coverage": "Gujranwala, Sialkot, Gujrat, Narowal, Hafizabad, Mandi Bahauddin",
                "color": "#41ab5d"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [73.35, 32.25], [73.65, 32.05], [74.60, 31.95], [75.15, 32.45],
                    [74.25, 32.95], [73.35, 32.85], [73.35, 32.25]
                ]]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "IESCO",
                "name": "Islamabad Electric Supply Company (IESCO)",
                "province": "Islamabad & Northern Punjab",
                "coverage": "Islamabad (ICT), Rawalpindi, Attock, Chakwal, Jhelum",
                "color": "#6a51a3"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [71.85, 32.75], [73.35, 32.85], [73.65, 33.95], [72.45, 33.90],
                    [71.85, 33.35], [71.85, 32.75]
                ]]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "PESCO",
                "name": "Peshawar Electric Supply Company (PESCO)",
                "province": "Khyber Pakhtunkhwa",
                "coverage": "Peshawar, Mardan, Swat, Abbottabad, Haripur, Mansehra, Kohat, Bannu, Dera Ismail Khan, Swabi, Nowshera",
                "color": "#e31a1c"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [70.15, 31.35], [71.15, 30.65], [70.95, 31.85], [71.25, 32.95],
                    [71.85, 32.75], [71.85, 33.35], [72.45, 33.90], [73.65, 33.95],
                    [73.85, 35.15], [72.45, 36.85], [71.35, 35.85], [71.45, 34.45],
                    [70.85, 33.45], [70.15, 31.35]
                ]]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "TESCO",
                "name": "Tribal Areas Electricity Supply Company (TESCO)",
                "province": "Merged Tribal Districts (KP)",
                "coverage": "Khyber, Bajaur, Mohmand, Kurram, Orakzai, North Waziristan, South Waziristan",
                "color": "#fb6a4a"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [69.30, 32.00], [70.15, 31.35], [70.85, 33.45], [71.45, 34.45],
                    [71.35, 35.05], [70.55, 34.15], [69.65, 33.15], [69.30, 32.00]
                ]]
            }
        }
    ]
}

ntdc_ke_interconnections = [
    {
        "name": "500/220 kV KKI Grid Station (KANUPP–KE Interconnection)",
        "voltage": "500 kV / 220 kV",
        "lat": 24.9211,
        "lon": 66.8436,
        "role": "Primary 500 kV National Grid & K-2/K-3 nuclear power evacuation interconnection near Mauripur / Hawkesbay."
    },
    {
        "name": "500/220 kV NKI Grid Station (New Karachi Interconnection)",
        "voltage": "500 kV / 220 kV",
        "lat": 25.0485,
        "lon": 67.1150,
        "role": "Major northern 500 kV NTDC–KE bulk power transfer point feeding North Karachi & Surjani corridors."
    },
    {
        "name": "220 kV KDA Scheme-33 Grid Station",
        "voltage": "220 kV / 132 kV",
        "lat": 24.9781,
        "lon": 67.1578,
        "role": "Legacy 220 kV NTDC–KE interconnection hub via Jamshoro–KDA-33 double-circuit lines."
    },
    {
        "name": "220 kV Dhabeji Grid Station (NOR-112 / KE)",
        "voltage": "220 kV / 132 kV",
        "lat": 24.8001,
        "lon": 67.5128,
        "role": "Eastern NTDC–KE interconnection point supporting Dhabeji SEZ, Gharo wind corridor & eastern Karachi."
    }
]

ke_major_grids = [
    {
        "name": "220 kV Bin Qasim (BQPS-I/II/III) Grid",
        "voltage": "220 kV / 132 kV",
        "lat": 24.7875,
        "lon": 67.3562,
        "role": "Main thermal generation evacuation & eastern industrial transmission hub."
    },
    {
        "name": "220 kV Pipri Grid Station",
        "voltage": "220 kV / 132 kV",
        "lat": 24.8595,
        "lon": 67.3450,
        "role": "Key 220 kV ring substation linking Bin Qasim, Dhabeji, and Korangi/Landhi."
    },
    {
        "name": "220 kV Baldia Grid Station",
        "voltage": "220 kV / 132 kV",
        "lat": 24.9482,
        "lon": 66.9355,
        "role": "Western 220 kV ring hub connecting KKI, HUBCO corridor, and SITE industrial area."
    },
    {
        "name": "220 kV Lalazar / Defence Grid Station",
        "voltage": "220 kV / 132 kV",
        "lat": 24.8350,
        "lon": 67.0325,
        "role": "Southern 220 kV GIS load-center grid feeding Clifton, DHA, and Saddar."
    },
    {
        "name": "220 kV SITE Grid Station",
        "voltage": "220 kV / 132 kV",
        "lat": 24.9045,
        "lon": 66.9930,
        "role": "Core industrial 220/132 kV transformation station for Sindh Industrial Trading Estate."
    },
    {
        "name": "220 kV Surjani Grid Station",
        "voltage": "220 kV / 132 kV",
        "lat": 25.0250,
        "lon": 67.0650,
        "role": "TP-1000 northern ring substation serving Surjani Town & New Karachi expansion."
    },
    {
        "name": "132 kV North Karachi Grid Station",
        "voltage": "132 kV / 11 kV",
        "lat": 24.9855,
        "lon": 67.0642,
        "role": "Major 132 kV distribution grid feeding North Karachi residential & industrial sectors."
    },
    {
        "name": "132 kV Federal B Area Grid Station",
        "voltage": "132 kV / 11 kV",
        "lat": 24.9365,
        "lon": 67.0785,
        "role": "Central district 132 kV substation serving FB Area, North Nazimabad, and Liaquatabad."
    },
    {
        "name": "132 kV Gulshan-e-Iqbal Grid Station",
        "voltage": "132 kV / 11 kV",
        "lat": 24.9180,
        "lon": 67.0970,
        "role": "High-density urban 132 kV grid serving Gulshan-e-Iqbal and University Road."
    },
    {
        "name": "132 kV Korangi Town Grid Station",
        "voltage": "132 kV / 11 kV",
        "lat": 24.8380,
        "lon": 67.1350,
        "role": "Major industrial & residential 132 kV hub for Korangi Industrial Area."
    },
    {
        "name": "132 kV Hub Chowki Grid Station",
        "voltage": "132 kV / 11 kV",
        "lat": 25.0280,
        "lon": 66.8980,
        "role": "Primary Balochistan border substation serving Hub industrial zone & Lasbela feeder."
    },
    {
        "name": "132 kV Uthal Grid Station",
        "voltage": "132 kV / 11 kV",
        "lat": 25.8072,
        "lon": 66.6219,
        "role": "Northern KE transmission substation supplying Uthal, Vinder, and Bela in Balochistan."
    }
]

m = folium.Map(location=[25.15, 67.05], zoom_start=7, tiles="CartoDB positron")

for feature in pakistan_discos_geojson["features"]:
    props = feature["properties"]
    fg = folium.FeatureGroup(name=f"Zone: {props['code']} ({props['province']})", show=True)

    folium.GeoJson(
        feature,
        style_function=lambda f, c=props["color"]: {
            "fillColor": c,
            "color": "#222222",
            "weight": 1.5,
            "fillOpacity": 0.25
        },
        highlight_function=lambda f: {
            "weight": 3,
            "fillOpacity": 0.5
        },
        tooltip=folium.GeoJsonTooltip(
            fields=["code", "name", "province", "coverage"],
            aliases=["Utility:", "Full Name:", "Region:", "Key Districts:"],
            style="background-color: white; color: #222; font-family: sans-serif; font-size: 12px; padding: 8px;"
        )
    ).add_to(fg)

    fg.add_to(m)

interconn_group = folium.FeatureGroup(name="NTDC–KE Interconnections (500/220 kV)", show=True)
for pt in ntdc_ke_interconnections:
    popup_html = f"""
    <b>{pt['name']}</b><br>
    <b>Voltage:</b> {pt['voltage']}<br>
    <b>Role:</b> {pt['role']}
    """
    folium.Marker(
        location=[pt["lat"], pt["lon"]],
        popup=folium.Popup(popup_html, max_width=280),
        tooltip=f"[Interconnection] {pt['name']}",
        icon=folium.Icon(color="red", icon="exchange", prefix="fa")
    ).add_to(interconn_group)
interconn_group.add_to(m)

ke_grids_group = folium.FeatureGroup(name="K-Electric Major Grids (220/132 kV)", show=True)
for grid in ke_major_grids:
    is_220 = "220 kV" in grid["voltage"]
    popup_html = f"""
    <b>{grid['name']}</b><br>
    <b>Voltage:</b> {grid['voltage']}<br>
    <b>Role:</b> {grid['role']}
    """
    folium.Marker(
        location=[grid["lat"], grid["lon"]],
        popup=folium.Popup(popup_html, max_width=280),
        tooltip=f"[{grid['voltage']}] {grid['name']}",
        icon=folium.Icon(
            color="orange" if is_220 else "cadetblue",
            icon="bolt",
            prefix="fa"
        )
    ).add_to(ke_grids_group)
ke_grids_group.add_to(m)

legend_html = """
<div style="position: fixed; bottom: 30px; right: 30px; z-index: 9999; background-color: white;
            padding: 10px 14px; border: 1px solid #ccc; border-radius: 6px; font-size: 12px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.15); line-height: 1.5;">
  <b>Grid & DISCO Map Legend</b><br>
  <span style="color:#d63e2a;">●</span> NTDC–KE Interconnection (500/220 kV)<br>
  <span style="color:#f69730;">●</span> K-Electric 220 kV Grid Station<br>
  <span style="color:#436978;">●</span> K-Electric 132 kV Grid Station<br>
  <hr style="margin: 6px 0;">
  <span style="color:#ff6600;">■</span> K-Electric &nbsp;
  <span style="color:#2b8cbe;">■</span> HESCO &nbsp;
  <span style="color:#08519c;">■</span> SEPCO<br>
  <span style="color:#8c6d31;">■</span> QESCO &nbsp;
  <span style="color:#31a354;">■</span> Punjab DISCOs &nbsp;
  <span style="color:#6a51a3;">■</span> IESCO<br>
  <span style="color:#e31a1c;">■</span> PESCO / TESCO
</div>
"""
m.get_root().html.add_child(folium.Element(legend_html))

folium.LayerControl(collapsed=True).add_to(m)
st_folium(m, width="100%", height=640)
