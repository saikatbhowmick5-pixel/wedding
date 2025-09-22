# pages/1_Events.py
import streamlit as st
from config import EVENTS
from utils import parse_event_dt, google_calendar_link, ics_bytes, fancy_title

st.set_page_config(page_title="Events & Schedule", page_icon="📅")
from utils import show_logo
show_logo(width=200)
# st.title("📅 Events & Schedule")
fancy_title("📅 Events & Schedule")
st.write("All times are in IST.")

for idx, ev in enumerate(EVENTS, start=1):
    dt_start = parse_event_dt(ev["date"], ev["start"])
    dt_end = parse_event_dt(ev["date"], ev["end"])

    with st.container(border=True):
        st.subheader(f"{ev['title']}")
        st.write(
            f"**Date:** {dt_start.strftime('%A, %d %B %Y')}  |  **Time:** {dt_start.strftime('%I:%M %p')} – {dt_end.strftime('%I:%M %p')}"
        )
        st.write(f"**Venue:** {ev['venue']['name']}  ")
        st.write(f"**Address:** {ev['venue']['address']}")
        if notes := ev.get("notes"):
            st.info(notes)

        col1, col2 = st.columns(2)
        with col1:
            ics = ics_bytes(
                ev["title"], dt_start, dt_end, f"{ev['venue']['name']}, {ev['venue']['address']}", ev.get("notes", "")
            )
            st.download_button(
                label="📥 Add to Calendar (.ics)",
                data=ics,
                file_name=f"{ev['title'].replace(' ', '_')}.ics",
                mime="text/calendar",
            )
        with col2:
            gcal_url = google_calendar_link(
                ev["title"], dt_start, dt_end, f"{ev['venue']['name']}, {ev['venue']['address']}", ev.get("notes", "")
            )
            st.link_button("➕ Add to Google Calendar", gcal_url, use_container_width=True)