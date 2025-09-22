# pages/3_Help_Desk.py
import streamlit as st
import db
from config import CONTACTS, ADMIN_PASS

st.set_page_config(page_title="Help Desk", page_icon="🆘")
from utils import show_logo, fancy_title
show_logo(width=200)
# st.title("🆘 Help Desk / Feedback")
fancy_title("🆘 Help Desk / Feedback")

st.write("Have a question about the venue, travel, timing, or anything else? Send us a note.")

with st.form("help_form", clear_on_submit=True):
    name = st.text_input("Your Name")
    contact = st.text_input("Phone or Email")
    category = st.selectbox("Topic", ["Travel", "Venue", "Timing", "Food", "Other"])
    message = st.text_area("Your Message")
    submitted = st.form_submit_button("Send")

    if submitted:
        if not name or not message:
            st.error("Please fill in your name and message.")
        else:
            db.add_message(name, contact, category, message)
            st.success("Thanks! We'll get back to you soon.")

st.divider()

st.subheader("Quick Contacts")
cols = st.columns(len(CONTACTS))
for c, person in zip(cols, CONTACTS):
    with c:
        st.markdown(f"**{person['name']}**")
        phone = person["phone"].replace(" ", "")
        st.markdown(f"📞 [Call] (tel:{phone})")
        st.markdown(f"💬 [WhatsApp](https://wa.me/{phone.replace('+','')})")

st.divider()

with st.expander("Organizer view (see submissions)"):
    pwd = st.text_input("Enter admin pass", type="password")
    if pwd == ADMIN_PASS:
        rows = db.list_messages(limit=200)
        if not rows:
            st.info("No messages yet.")
        else:
            for r in rows:
                with st.container(border=True):
                    st.markdown(f"**{r['name']}**  ·  _{r['category']}_  ·  {r['created_at']}")
                    if r.get("contact"):
                        st.caption(r['contact'])
                    st.write(r['message'])
    elif pwd:
        st.error("Incorrect password.")