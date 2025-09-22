# pages/4_Photo_Uploads.py
import io
import uuid
import pathlib
from PIL import Image
import streamlit as st
import db

import warnings
warnings.filterwarnings('ignore')

UPLOAD_DIR = pathlib.Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

st.set_page_config(page_title="Photo Uploads", page_icon="📸")
from utils import show_logo, fancy_title
show_logo(width=200)
# st.title("📸 Share Your Photos")
fancy_title("📸 Share Your Photos")

st.write("Upload your favourite moments from the events. JPEG/PNG only. Max ~15 MB per file.")

with st.form("photo_form"):
    name = st.text_input("Your Name")
    caption = st.text_input("Caption (optional)")
    files = st.file_uploader("Select photos", type=["jpg", "jpeg", "png"], accept_multiple_files=True)
    submitted = st.form_submit_button("Upload")

if submitted:
    if not name:
        st.error("Please enter your name.")
    elif not files:
        st.error("Please select at least one image.")
    else:
        saved = 0
        for f in files:
            try:
                img = Image.open(f).convert("RGB")
                # Light compression/resizing for web
                max_w = 1600
                if img.width > max_w:
                    ratio = max_w / img.width
                    img = img.resize((max_w, int(img.height * ratio)))
                buff = io.BytesIO()
                img.save(buff, format="JPEG", quality=85, optimize=True)
                buff.seek(0)

                fname = f"{uuid.uuid4().hex}.jpg"
                outpath = UPLOAD_DIR / fname
                with open(outpath, "wb") as out:
                    out.write(buff.read())

                db.add_photo(name=name, caption=caption, filename=str(outpath))
                saved += 1
            except Exception as e:
                st.error(f"Failed to process {f.name}: {e}")
        if saved:
            st.success(f"Uploaded {saved} photo(s). Thank you!")
            if st.button("➡️ Go to Gallery"):
                st.switch_page("pages/5_Gallery.py")

st.divider()

st.subheader("Latest Uploads")
rows = db.list_photos(limit=60)
if not rows:
    st.info("No photos yet. Be the first to share!")
else:
    cols = st.columns(3)
    for i, r in enumerate(rows):
        with cols[i % 3]:
            st.image(r["filename"], use_container_width=True, caption=(r.get("caption") or f"by {r.get('name','Guest')}") )