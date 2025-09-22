# pages/5_Gallery.py
import streamlit as st
import db

import warnings
warnings.filterwarnings('ignore')

st.set_page_config(page_title="Photo Gallery", page_icon="🖼️")
from utils import show_logo, fancy_title
show_logo(width=200)
# st.title("🖼️ Photo Gallery")
fancy_title("🖼️ Photo Gallery")

# Ask user name once for likes/comments
if "guest_name" not in st.session_state:
    st.session_state["guest_name"] = ""

with st.expander("Set your display name for likes & comments", expanded=not bool(st.session_state["guest_name"])):
    name = st.text_input("Your Name", value=st.session_state["guest_name"], key="guest_name_input")
    if st.button("Save Name"):
        st.session_state["guest_name"] = name.strip()
        if not st.session_state["guest_name"]:
            st.warning("Name can't be empty for liking and commenting.")
        else:
            st.success(f"Saved as {st.session_state['guest_name']}")
            st.rerun()

photos = db.list_photos(limit=500)
if not photos:
    st.info("No photos yet. Upload some on the 'Photo Uploads' page!")
else:
    cols = st.columns(3)
    for i, p in enumerate(photos):
        with cols[i % 3]:
            with st.container(border=True):
                st.image(p["filename"], use_container_width=True, caption=(p.get("caption") or f"by {p.get('name','Guest')}") )

                # Like section
                user = st.session_state.get("guest_name", "").strip()
                liked = db.has_liked(p["id"], user) if user else False
                likes = db.like_count(p["id"]) 

                like_col, count_col = st.columns([2,1])
                with like_col:
                    if not user:
                        st.button("👍 Like (set name above)", key=f"like_btn_disabled_{p['id']}")
                    else:
                        if liked:
                            if st.button("💖 Liked (undo)", key=f"unlike_{p['id']}"):
                                db.unlike_photo(p["id"], user)
                                st.rerun()
                        else:
                            if st.button("👍 Like", key=f"like_{p['id']}"):
                                db.like_photo(p["id"], user)
                                st.rerun()
                with count_col:
                    st.markdown(f"**{likes}** ❤️")

                # Comments
                with st.expander("💬 Comments"):
                    existing = db.list_comments(p["id"], limit=50)
                    if not existing:
                        st.caption("No comments yet.")
                    else:
                        for c in existing:
                            st.markdown(f"**{c['user_name']}** · _{c['created_at']}_")
                            st.write(c["comment"])
                            st.markdown("---")

                    st.markdown("**Add a comment**")
                    if not user:
                        st.info("Set your name above to comment.")
                    else:
                        with st.form(f"comment_form_{p['id']}", clear_on_submit=True):
                            text = st.text_area("", placeholder="Write something nice…", key=f"comment_text_{p['id']}")
                            submit = st.form_submit_button("Post")
                            if submit:
                                if text.strip():
                                    db.add_comment(p["id"], user, text.strip())
                                    st.success("Comment posted!")
                                    st.rerun()
                                else:
                                    st.error("Comment can't be empty.")