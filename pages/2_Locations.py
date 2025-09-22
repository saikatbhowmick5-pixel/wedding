# pages/2_Locations.py
import streamlit as st
import folium
from streamlit_folium import st_folium
from config import EVENTS
from utils import google_maps_link, fancy_title

st.set_page_config(page_title="Locations", page_icon="🗺️")
from utils import show_logo
show_logo(width=200)
# st.title("🗺️ Venues & Directions")
fancy_title("🗺️ Venues & Directions")

# Center map on the first venue
center = (EVENTS[0]["venue"]["lat"], EVENTS[0]["venue"]["lon"]) if EVENTS else (22.5726, 88.3639)
m = folium.Map(location=center, zoom_start=11)

for ev in EVENTS:
    v = ev["venue"]
    label = f"{ev['title']} – {v['name']}"
    popup = f"<b>{ev['title']}</b><br>{v['name']}<br>{v['address']}"
    folium.Marker(
        location=(v["lat"], v["lon"]),
        popup=popup,
        tooltip=label,
        icon=folium.Icon(icon="heart", prefix="fa", color="red"),
    ).add_to(m)

st_folium(m, width=720, height=450)

st.divider()

for ev in EVENTS:
    v = ev["venue"]
    st.subheader(ev["title"])
    st.write(f"**{v['name']}**  ")
    st.write(v["address"])
    maps_url = google_maps_link(v["lat"], v["lon"], v["name"])
    st.link_button("📍 Open in Google Maps", maps_url)