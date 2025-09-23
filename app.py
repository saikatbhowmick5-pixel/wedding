# app.py
import pathlib
import streamlit as st

from config import SITE_TITLE, TAGLINE, FONT_BODY, FONT_HEADING, bride, groom
import db
from utils import show_logo, fancy_title, couple_intro
import pandas as pd

import uuid
from urllib.parse import quote_plus

import warnings
warnings.filterwarnings('ignore')

# Ensure folders exist
pathlib.Path("uploads").mkdir(exist_ok=True)
pathlib.Path("data").mkdir(exist_ok=True)

db.init_db()

st.set_page_config(
    page_title=SITE_TITLE,
    page_icon="💍",
    layout="centered",
)

# Hero logo on Home
show_logo(width=360)

# st.title(SITE_TITLE)
# st.subheader(TAGLINE)

fancy_title(SITE_TITLE,
            TAGLINE,
            header_font="Dancing Script",   # curvy calligraphic header
            sub_font="Funnel Sans",          # clean sans subheader
            header_wght="400",
            sub_wght="500")

st.success("Welcome! Use the sidebar to view the schedule, locations, ask for help, or upload your photos.")

# Quick Links (robust fallback using switch_page)
with st.container():
    st.markdown("### Quick Links")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("📅 Events & Schedule", use_container_width=True):
            st.switch_page("pages/1_Events.py")
    with c2:
        if st.button("🗺️ Locations & Directions", use_container_width=True):
            st.switch_page("pages/2_Locations.py")

    c3, c4 = st.columns(2)
    with c3:
        if st.button("🆘 Help Desk / Feedback", use_container_width=True):
            st.switch_page("pages/3_Help_Desk.py")
    with c4:
        if st.button("📸 Upload Photos", use_container_width=True):
            st.switch_page("pages/4_Photo_Uploads.py")

    # Full gallery link
    if st.button("🖼️ Photo Gallery", use_container_width=True):
        st.switch_page("pages/5_Gallery.py")

# Sidebar navigation (same fallback)
with st.sidebar:
    st.header("Navigate")
    if st.button("🏠 Home"):
        st.switch_page("app.py")
    if st.button("📅 Events & Schedule"):
        st.switch_page("pages/1_Events.py")
    if st.button("🗺️ Locations & Directions"):
        st.switch_page("pages/2_Locations.py")
    if st.button("🆘 Help Desk / Feedback"):
        st.switch_page("pages/3_Help_Desk.py")
    if st.button("📸 Upload Photos"):
        st.switch_page("pages/4_Photo_Uploads.py")
    if st.button("🖼️ Photo Gallery"):
        st.switch_page("pages/5_Gallery.py")

# st.caption("Tip: After editing **config.py**, just rerun: `streamlit run app.py`.")

st.divider()

couple_intro(
    bride, groom,
    section_title="Meet the Couple",
    image_height_px=360,                 # adjust to taste (both sides stay identical)
    label_color="#9aa3af",               # lighter labels
    value_color="#4b5563",               # softer values
)

st.divider()

st.caption("Built with ❤️ in Streamlit. Times shown in IST.")