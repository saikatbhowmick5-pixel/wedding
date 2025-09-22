# config.py
# ——— Edit this file with your real details ———
from datetime import date

SITE_TITLE = "Debika ❤ Saikat | Wedding"
TAGLINE = "You're invited! Join us to celebrate."
TIMEZONE = "Asia/Kolkata"


# Path to your logo image used on all pages (favicon + header)
# Save the provided logo as: assets/wedding_logo.png
LOGO_PATH = "assets/wedding_logo.PNG"

FONT_HEADING = "Imperial Script"
FONT_BODY = "Poppins:300,500,700"

# Primary contacts shown on Help page (click‑to‑call/WhatsApp)
CONTACTS = [
    {"name": "Saikat (Groom)", "phone": "+917980075376"},
    {"name": "Debika (Bride)", "phone": "+919874038284"},
    {"name": "Harsha (Groom's Father)", "phone": "+919831457927"},
    {"name": "Dipti (Bride's Mother)", "phone": "+918420219291"},
    {"name": "Ila (Groom's Mother)", "phone": "+916290232159"},
]

# Simple admin pass to reveal submissions in organizer view
ADMIN_PASS = "Tintintistawedding@2025"

# Events – sample placeholders, please replace with exact details
# date: YYYY, M, D ; time: "HH:MM" 24‑hr
EVENTS = [
    {
        "title": "গায়ে হলুদ (বরের বাড়ি) । Haldi Ceremony (Groom's End)",
        "date": (2025, 12, 15),
        "start": "10:00",
        "end": "12:00",
        "venue": {
            "name": "Shikhar Saudha",
            "address": "26, Paramhansa Dev Road, Nabagram, Konnagar, Hooghly, 712246",
            "lat": 22.71081913145355,
            "lon": 88.33703263530516,
        },
        "notes": "Close family & friends. Yellow attire welcome!",
    },
    {
        "title": "গায়ে হলুদ (কনের বাড়ি) । Haldi Ceremony (Bride's End)",
        "date": (2025, 12, 15),
        "start": "13:00",
        "end": "15:00",
        "venue": {
            "name": "Anuradha Palace",
            "address": "460, Rathin Paul Sarani, Natun Gram, Rishra, Pandit Satghara, West Bengal, 712250",
            "lat": 22.72600,
            "lon": 88.33559,
        },
        "notes": "Close family & friends. Yellow attire welcome!.",
    },
    {
        "title": "শুভ বিবাহ | Wedding Ceremony",
        "date": (2025, 12, 15),
        "start": "18:30",
        "end": "23:30",
        "venue": {
            "name": "Anuradha Palace",
            "address": "460, Rathin Paul Sarani, Natun Gram, Rishra, Pandit Satghara, West Bengal, 712250",
            "lat": 22.72600,
            "lon": 88.33559,
        },
        "notes": "Baraat at 6:30 PM, Pheras approx. 7:30 PM.",
    },
    {
        "title": "বৌভাত । Reception",
        "date": (2025, 12, 17),
        "start": "19:00",
        "end": "22:30",
        "venue": {
            "name": "Sanghati Bhavan",
            "address": "23, Harisabha Rd, Nabagram, Konnagar, Hooghly, West Bengal 712246",
            "lat": 22.708542202396984,
            "lon": 88.33818308290633,
        },
        "notes": "Formal/elegant attire.",
    },
]

bride = {
    "name": "Debika Banerjee",
    "father": "Late Mr. Swapan Banerjee",
    "mother": "Mrs. Dipti Banerjee",
    "hobby": ["Badminton", "Travel", "Reading", "Painting", "Singing"],
    "photo": "assets/bride.jpg",
}
groom = {
    "name": "Saikat Bhowmick",
    "father": "Mr. Harsha Bhowmick",
    "mother": "Mrs. Ila Bhowmick",
    "hobby": ["Cricket", "Travel", "Badminton", "Gaming"],
    "photo": "assets/groom.jpg",
}