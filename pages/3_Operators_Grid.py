import streamlit as st

st.set_page_config(page_title="Pakistan Grid Operators", layout="wide")
st.title("Pakistan System & Distribution Operators")
st.write("Overview of transmission, distribution, and utility operators across Pakistan.")

operators = [
    {"Operator": "NTDC / System Operator (NGC)", "Role": "High-voltage transmission (500 kV / 220 kV) & system operation", "Coverage": "National (excluding K-Electric service territory)"},
    {"Operator": "K-Electric", "Role": "Vertically integrated generation, transmission & distribution", "Coverage": "Karachi & adjoining Dhabeji / Hub areas"},
    {"Operator": "LESCO / IESCO / MEPCO / FESCO / GEPCO", "Role": "Distribution Companies (DISCOs)", "Coverage": "Punjab & Islamabad"},
    {"Operator": "PESCO / TESCO", "Role": "Distribution Companies", "Coverage": "Khyber Pakhtunkhwa & merged tribal districts"},
    {"Operator": "HESCO / SEPCO", "Role": "Distribution Companies", "Coverage": "Sindh (outside K-Electric)"},
    {"Operator": "QESCO", "Role": "Distribution Company", "Coverage": "Balochistan"}
]

st.dataframe(operators, use_container_width=True)
