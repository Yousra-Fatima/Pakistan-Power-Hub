import json
import streamlit as st

st.set_page_config(page_title="Pakistan Grid Codes", layout="wide")
st.title("Pakistan Grid Codes & Compliance Directory")
st.write("Links to connection codes and rules covering Generators, BESS, HVDC, and Demand.")

with open("data/grid_codes.json", "r", encoding="utf-8") as f:
    codes = json.load(f)

cat_filter = st.multiselect(
    "Filter by Asset Category",
    ["Generators", "BESS", "HVDC", "Demand"],
    default=["Generators", "BESS", "HVDC", "Demand"]
)
hide_paywalled = st.checkbox("Hide paywalled international standards")

for code in codes:
    if not any(c in code["categories"] for c in cat_filter):
        continue
    if hide_paywalled and code["paywalled"]:
        continue

    with st.container(border=True):
        c1, c2 = st.columns([4, 1])
        with c1:
            st.subheader(f"[{code['title']}]({code['url']})")
            tags = " · ".join([f"`{c}`" for c in code["categories"]])
            paywall_badge = " 🔒 `Paywalled`" if code["paywalled"] else " 🟢 `Open Access`"
            st.markdown(f"{tags} | {paywall_badge}")
            st.write(code["notes"])
        with c2:
            st.caption(f"**Authority:** {code['authority']}")
            st.caption(f"**Status:** {code['latest_version']}")
