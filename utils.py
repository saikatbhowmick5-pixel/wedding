# utils.py
from datetime import datetime
from urllib.parse import quote
from zoneinfo import ZoneInfo
import uuid, base64, mimetypes, os
import streamlit as st

from config import TIMEZONE

TZ = ZoneInfo(TIMEZONE)

def parse_event_dt(date_tuple, time_str):
    """Return a timezone‑aware datetime in local TZ."""
    y, m, d = date_tuple
    hh, mm = map(int, time_str.split(":"))
    return datetime(y, m, d, hh, mm, tzinfo=TZ)


def gcal_fmt(dt):
    """Google Calendar expects UTC in YYYYMMDDTHHMMSSZ."""
    dt_utc = dt.astimezone(ZoneInfo("UTC"))
    return dt_utc.strftime("%Y%m%dT%H%M%SZ")


def google_calendar_link(title, dt_start_local, dt_end_local, location_text, notes=""):
    dates = f"{gcal_fmt(dt_start_local)}/{gcal_fmt(dt_end_local)}"
    base = "https://www.google.com/calendar/render?action=TEMPLATE"
    params = (
        f"&text={quote(title)}"
        f"&dates={dates}"
        f"&location={quote(location_text)}"
        f"&details={quote(notes)}"
        f"&ctz={quote(TIMEZONE)}"
    )
    return base + params


def ics_bytes(title, dt_start_local, dt_end_local, location_text, notes=""):
    uid = f"{uuid.uuid4()}@wedding"
    def fmt(dt):
        return dt.astimezone(ZoneInfo("UTC")).strftime("%Y%m%dT%H%M%SZ")
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Wedding Guest App//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "BEGIN:VEVENT",
        f"UID:{uid}",
        f"DTSTAMP:{fmt(datetime.now(TZ))}",
        f"DTSTART:{fmt(dt_start_local)}",
        f"DTEND:{fmt(dt_end_local)}",
        f"SUMMARY:{title}",
        f"LOCATION:{location_text}",
        f"DESCRIPTION:{notes}",
        "END:VEVENT",
        "END:VCALENDAR",
    ]
    payload = "\r\n".join(lines).encode("utf-8")
    return payload


def google_maps_link(lat: float, lon: float, label: str = ""):
    url = f"https://www.google.com/maps/search/?api=1&query={lat}%2C{lon}"
    if label:
        url += f"&query_place_id={quote(label)}"
    return url

def show_logo(width: int = 320):
    """Show the wedding logo at the top of the page if available."""
    try:
        import streamlit as st
        path = "assets/wedding_logo.PNG"
        if path:
            # center the logo
            c1, c2, c3 = st.columns([1,2,1])
            with c2:
                st.image(path, width=width)
            st.write("")
    except Exception:
        pass

def fancy_title(
    title: str,
    subtitle: str | None = None,
    align: str = "center",
    *,
    header_font: str = "Great Vibes",
    sub_font: str = "Poppins",
    header_wght: str = "400",
    sub_wght: str = "400",
    title_size: int = 56,
    subtitle_size: int = 16,
    gradient_colors: tuple[str, ...] = ("#ff6aa2", "#ffb86c", "#ffd56a"),
    subtitle_color: str = "#7a7a7a",
    text_shadow: bool = True,
    show_hr: bool = True,
):
    import streamlit as st
    from urllib.parse import quote_plus
    import uuid

    align_css = align if align in {"left","right","center"} else "center"
    uid = f"ft-{uuid.uuid4().hex[:8]}"
    title_cls = f"hero-title-{uid}"
    sub_cls   = f"hero-sub-{uid}"
    hr_cls    = f"hero-hr-{uid}"

    gf = []
    if header_font:
        gf.append(f"@import url('https://fonts.googleapis.com/css2?family={quote_plus(header_font)}:wght@{header_wght}&display=swap');")
    if sub_font and (sub_font != header_font or sub_wght != header_wght):
        gf.append(f"@import url('https://fonts.googleapis.com/css2?family={quote_plus(sub_font)}:wght@{sub_wght}&display=swap');")

    gradient_css = (
        f"background: linear-gradient(90deg,{','.join(gradient_colors)});"
        f"-webkit-background-clip: text; background-clip: text; color: transparent;"
        if gradient_colors else "color: inherit;"
    )
    shadow_css = "text-shadow: 0 4px 18px rgba(0,0,0,0.12);" if text_shadow else ""

    # Prebuild HTML chunks (no nested f-strings in {...})
    title_html = f"<h1 class='{title_cls}' style=\"font-family:'{header_font}', cursive !important;\">{title}</h1>"
    subtitle_html = (
        f"<p class='{sub_cls}' style=\"font-family:'{sub_font}', sans-serif !important;\">{subtitle}</p>"
        if subtitle else ""
    )
    hr_html = f"<hr class='{hr_cls}'/>" if show_hr else ""

    st.markdown(
        f"""
        <style>
        {' '.join(gf)}
        .{title_cls} {{
            font-family: '{header_font}', cursive !important;
            font-weight: {header_wght.split(';')[0]} !important;
            font-size: {title_size}px;
            line-height: 1.1;
            text-align: {align_css};
            {gradient_css}
            {shadow_css}
            margin: 0.15rem 0 0.3rem 0;
        }}
        .{sub_cls} {{
            font-family: '{sub_font}', sans-serif !important;
            font-weight: {sub_wght.split(';')[0]} !important;
            text-align: {align_css};
            font-size: {subtitle_size}px;
            color: {subtitle_color};
            margin-top: 0;
            margin-bottom: 0.75rem;
        }}
        .{hr_cls} {{
            border: none;
            height: 1px;
            background: linear-gradient(90deg,transparent,#f4b7c3,transparent);
            margin: 0.75rem 0 0.75rem 0;
        }}
        @media (max-width: 640px) {{
            .{title_cls} {{ font-size: {int(title_size * 0.66)}px; }}
            .{sub_cls}   {{ font-size: {int(subtitle_size * 0.9)}px; }}
        }}
        </style>

        {title_html}
        {subtitle_html}
        {hr_html}
        """,
        unsafe_allow_html=True,
    )

def couple_intro(
    bride: dict,
    groom: dict,
    section_title: str = "Meet the Couple",
    *,
    image_height_px: int = 420,
    image_border_radius_px: int = 16,
    name_color: str = "#4b5563",
    label_color: str = "#a3a3a3",
    value_color: str = "#6b7280",
    badge_bg: str = "rgba(255,255,255,0.14)",
    badge_border: str = "rgba(255,255,255,0.22)",
):
    uid = f"ci-{uuid.uuid4().hex[:8]}"
    cls = {
        "title": f"ci-title-{uid}",
        "row": f"ci-row-{uid}",
        "card": f"ci-card-{uid}",
        "head": f"ci-head-{uid}",      # <-- header "patch"
        "badge": f"ci-badge-{uid}",    # <-- centered label text
        "imgwrap": f"ci-imgwrap-{uid}",
        "name": f"ci-name-{uid}",
        "meta": f"ci-meta-{uid}",
        "label": f"ci-label-{uid}",
        "value": f"ci-value-{uid}",
    }

    def _img_src(path_or_url: str) -> str:
        if not path_or_url:
            return ""
        if path_or_url.startswith(("http://", "https://", "data:")):
            return path_or_url
        if not os.path.exists(path_or_url):
            return ""
        mime, _ = mimetypes.guess_type(path_or_url)
        mime = mime or "image/jpeg"
        with open(path_or_url, "rb") as f:
            b64 = base64.b64encode(f.read()).decode("utf-8")
        return f"data:{mime};base64,{b64}"

    def _hobbies(x):
        if isinstance(x, (list, tuple)): return ", ".join(map(str, x))
        return str(x) if x else "—"

    # ---------------- CSS ----------------
    st.markdown(f"""
        <style>
        /* Google font for the badge */
        @import url('https://fonts.googleapis.com/css2?family=Rouge+Script&display=swap');

        .{cls['title']} {{
            text-align: center; font-size: 26px;
            margin: 0.25rem 0 0.5rem 0;
            background: linear-gradient(90deg,#ff6aa2,#ffb86c,#ffd56a);
            -webkit-background-clip: text; background-clip: text; color: transparent;
            letter-spacing: .2px;
        }}
        .{cls['row']} {{
            display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-top: 0;
        }}
        .{cls['card']} {{
            background: rgba(255,255,255,0.06);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 18px;
            padding: 14px; box-shadow: 0 8px 28px rgba(0,0,0,0.10);
        }}
        /* The top rounded "patch" */
        .{cls['head']} {{
            width: 100%;
            height: 40px;                       /* patch height */
            background: {badge_bg};
            border: 1px solid {badge_border};
            border-radius: 9999px;
            display: flex; align-items: center; justify-content: center;
            margin-bottom: 10px;
        }}
        /* Centered badge text in Rouge Script */
        .{cls['badge']} {{
            font-family: 'Rouge Script', cursive;
            font-size: 26px; line-height: 1;
            color: #8B0000;                      /* light on dark */
            letter-spacing: .3px;
        }}
        /* Fixed-size crop box */
        .{cls['imgwrap']} {{
            width: 100%; height: {image_height_px}px; overflow: hidden;
            border-radius: {image_border_radius_px}px;
            box-shadow: 0 8px 24px rgba(0,0,0,0.18); margin-bottom: 12px;
        }}
        .{cls['imgwrap']} img {{
            width: 100%; height: 100%; object-fit: cover; object-position: center; display: block;
        }}
        .{cls['name']} {{
            font-size: 21px; font-weight: 700; margin: 0 0 8px 0; text-align: center; color: {name_color};
        }}
        .{cls['meta']} {{
            display: grid; grid-template-columns: 110px 1fr; gap: 6px 10px;
            align-items: start; font-size: 15px; line-height: 1.45;
        }}
        .{cls['label']} {{ color: {label_color}; text-align: right; padding-right: 6px; }}
        .{cls['value']} {{ color: {value_color}; font-weight: 500; }}

        @media (max-width: 780px) {{
            .{cls['row']} {{ grid-template-columns: 1fr; }}
            .{cls['imgwrap']} {{ height: {int(image_height_px*0.75)}px; }}
        }}
        </style>
    """, unsafe_allow_html=True)

    st.markdown(f"<div class='{cls['title']}'>{section_title}</div>", unsafe_allow_html=True)

    def _card(person: dict, badge_text: str):
        name = person.get("name","—")
        father = person.get("father","—")
        mother = person.get("mother","—")
        hobby  = _hobbies(person.get("hobby"))
        src    = _img_src(person.get("photo",""))

        st.markdown(f"<div class='{cls['card']}'>", unsafe_allow_html=True)

        # centered badge INSIDE the rounded patch
        st.markdown(f"<div class='{cls['head']}'><span class='{cls['badge']}'>{badge_text}</span></div>",
                    unsafe_allow_html=True)

        # image (embedded to avoid spacing glitches)
        if src:
            st.markdown(f"<div class='{cls['imgwrap']}'><img src='{src}'/></div>", unsafe_allow_html=True)
        else:
            st.markdown(
                f"<div class='{cls['imgwrap']}' style='display:flex;align-items:center;justify-content:center;color:#9ca3af;'>No image</div>",
                unsafe_allow_html=True
            )

        st.markdown(f"<div class='{cls['name']}'>{name}</div>", unsafe_allow_html=True)
        st.markdown(
            f"""
            <div class="{cls['meta']}">
                <div class="{cls['label']}">Father</div><div class="{cls['value']}">{father}</div>
                <div class="{cls['label']}">Mother</div><div class="{cls['value']}">{mother}</div>
                <div class="{cls['label']}">Hobby</div><div class="{cls['value']}">{hobby}</div>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.markdown("</div>", unsafe_allow_html=True)

    # centered layout (optional: adjust side spacers)
    col1, col2 = st.columns(2, gap="large")
    with col1: _card(bride, "Bride")
    with col2: _card(groom, "Groom")