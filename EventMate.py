import base64
import html
import json
import math
import uuid
import streamlit as st
import streamlit.components.v1 as components

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="EVENTMATE",
    page_icon="〰️",
    layout="centered",
)

# --- SOFT EDITORIAL APP PALETTE CSS (#F9F4E8, #F9DF74, #F8BBD8, #95AC6A, #B6C7E8, #111111) ---
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Anton&family=Space+Grotesk:wght@400;600;700;900&display=swap');

.stApp {
    background-color: #F9F4E8;
    font-family: 'Space Grotesk', sans-serif;
    color: #111111;
}

header[data-testid="stHeader"], footer {
    visibility: hidden;
}

.cookie-popup-card {
    background-color: #FFFDF7;
    border: 3px solid #111111;
    border-radius: 24px;
    padding: 18px 20px;
    box-shadow: 6px 6px 0px #111111;
    backdrop-filter: blur(2px);
    margin-bottom: 12px;
}

.eventmate-banner {
    background-color: #F9DF74;
    border: 2px solid #111111;
    border-bottom: none;
    border-radius: 26px 26px 0 0;
    padding: 16px 18px 8px 18px;
    text-align: center;
    margin-bottom: 0;
}

.eventmate-wave-wrap {
    margin-top: -1px;
    margin-bottom: 14px;
    line-height: 0;
}

.brand-title {
    font-family: 'Anton', 'Space Grotesk', sans-serif;
    font-weight: 900;
    font-size: 2.35rem;
    letter-spacing: 0.8px;
    line-height: 1;
    color: #111111;
    margin-top: 4px;
}

.hero-title {
    font-family: 'Anton', sans-serif;
    font-size: 3.1rem;
    line-height: 0.95;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    color: #111111;
    margin-bottom: 0.3rem;
}

.sticker-sage {
    display: inline-block;
    background-color: #95AC6A;
    color: #111111;
    font-weight: 700;
    font-size: 0.78rem;
    padding: 4px 12px;
    border: 2px solid #111111;
    border-radius: 999px;
    box-shadow: 2.5px 2.5px 0px #111111;
    margin-bottom: 8px;
}

.sticker-pink {
    display: inline-block;
    background-color: #F8BBD8;
    color: #111111;
    font-weight: 700;
    font-size: 0.78rem;
    padding: 3px 10px;
    border: 2px solid #111111;
    border-radius: 999px;
    transform: rotate(2deg);
    box-shadow: 2.5px 2.5px 0px #111111;
}

.sticker-yellow {
    display: inline-block;
    background-color: #F9DF74;
    color: #111111;
    font-weight: 700;
    font-size: 0.78rem;
    padding: 3px 10px;
    border: 2px solid #111111;
    border-radius: 999px;
    box-shadow: 2.5px 2.5px 0px #111111;
}

.sticker-berry {
    display: inline-block;
    background-color: #F9DF74;
    color: #111111;
    font-weight: 700;
    font-size: 0.78rem;
    padding: 3px 10px;
    border: 2px solid #111111;
    border-radius: 999px;
    box-shadow: 2.5px 2.5px 0px #111111;
}

.brutal-card {
    background-color: #FFFDF7;
    color: #111111;
    border: 2px solid #111111;
    border-radius: 22px;
    padding: 16px 18px;
    box-shadow: 4px 4px 0px #111111;
    margin-bottom: 14px;
}

.brutal-card-yellow {
    background-color: #F9DF74;
    color: #111111;
    border: 2px solid #111111;
    border-radius: 24px;
    padding: 18px 20px;
    box-shadow: 4px 4px 0px #111111;
    margin-bottom: 14px;
}

.brutal-card-festival {
    background: linear-gradient(135deg, #2A1B2E 0%, #7B3F46 55%, #E89968 100%);
    color: #FFFDF7;
    border: 2.5px solid #111111;
    border-radius: 24px;
    padding: 20px 22px;
    box-shadow: 4px 4px 0px #111111;
    margin-top: 8px;
    margin-bottom: 14px;
}

.brutal-card-sage {
    background-color: #95AC6A;
    color: #111111;
    border: 2px solid #111111;
    border-radius: 20px;
    padding: 14px 16px;
    box-shadow: 4px 4px 0px #111111;
    margin-bottom: 14px;
}

.brutal-card-pink {
    background-color: #F8BBD8;
    color: #111111;
    border: 2px solid #111111;
    border-radius: 20px;
    padding: 14px 16px;
    box-shadow: 4px 4px 0px #111111;
    margin-bottom: 14px;
}

.brutal-card-blue {
    background-color: #B6C7E8;
    color: #111111;
    border: 2px solid #111111;
    border-radius: 20px;
    padding: 14px 16px;
    box-shadow: 4px 4px 0px #111111;
    margin-bottom: 14px;
}

/* Schedule card top half: flat bottom edge that meets the button bar cleanly */
.schedule-card-top {
    color: #111111;
    border-top: 2px solid #111111;
    border-left: 2px solid #111111;
    border-right: 2px solid #111111;
    border-bottom: none;
    border-radius: 22px 22px 0 0;
    padding: 14px 18px 6px 18px;
    margin-bottom: 0;
    box-shadow: 4px 0px 0px #111111;
}

/* Schedule card bottom bar: completes the card border and 4px 4px shadow */
div[data-testid="stHorizontalBlock"]:has(div[class*="st-key-btn_notify_"]),
div[data-testid="stHorizontalBlock"]:has(div[class*="st-key-btn_del_"]) {
    background-color: #FFFDF7;
    border-left: 2px solid #111111;
    border-right: 2px solid #111111;
    border-bottom: 2px solid #111111;
    border-radius: 0 0 22px 22px;
    padding: 4px 18px 14px 18px;
    margin-top: -16px;
    margin-bottom: 14px;
    box-shadow: 4px 4px 0px #111111;
    display: flex !important;
    flex-direction: row !important;
    justify-content: flex-end !important;
    align-items: center !important;
    gap: 8px !important;
}

div[data-testid="stHorizontalBlock"]:has(div[class*="st-key-btn_del_done_"]) {
    background-color: #EFEAE0 !important;
    display: flex !important;
    flex-direction: row !important;
    justify-content: flex-end !important;
    align-items: center !important;
}

div[data-testid="stHorizontalBlock"]:has(div[class*="st-key-btn_del_done_"]) > div:last-child {
    margin-left: auto !important;
    flex: 0 0 auto !important;
    width: auto !important;
}
div[data-testid="column"]:has(div[class*="st-key-btn_del_done_"]),
div[data-testid="stColumn"]:has(div[class*="st-key-btn_del_done_"]) {
    display: flex !important;
    justify-content: flex-end !important;
    margin-left: auto !important;
}
div[class*="st-key-btn_del_done_"] {
    margin-left: auto !important;
    width: auto !important;
}

div[data-testid="stHorizontalBlock"]:has(div[class*="st-key-btn_notify_"]) > div,
div[data-testid="stHorizontalBlock"]:has(div[class*="st-key-btn_del_"]) > div {
    flex: 0 0 auto !important;
    width: auto !important;
    min-width: 0 !important;
}

/* Small badge-sized buttons on the right side of schedule cards */
div[class*="st-key-btn_notify_"] button,
div[class*="st-key-btn_del_"] button {
    width: auto !important;
    background-color: #111111 !important;
    color: #FFFDF7 !important;
    border: 2px solid #111111 !important;
    border-radius: 999px !important;
    padding: 3px 10px !important;
    min-height: 0 !important;
    height: auto !important;
    font-size: 0.75rem !important;
    line-height: 1.2 !important;
    box-shadow: 2px 2px 0px #F8BBD8 !important;
}

div[class*="st-key-btn_notify_"] button[kind="primary"] {
    background-color: #F9DF74 !important;
    color: #111111 !important;
    box-shadow: 2px 2px 0px #111111 !important;
}

/* Sprach-Auswahl als Karte im Bereich Benachrichtigungen */
div.st-key-lang_box {
    box-sizing: border-box !important;
    width: 100% !important;
    max-width: 100% !important;
    background-color: #FFFDF7;
    border: 2px solid #111111;
    border-radius: 22px;
    padding: 12px 18px 14px 18px;
    box-shadow: 4px 4px 0px #111111;
    margin-bottom: 14px;
}
/* Auswahlfeld füllt genau die Breite der Karte aus */
div.st-key-lang_box div[data-testid="stSelectbox"],
div.st-key-lang_box div[data-testid="stElementContainer"],
div.st-key-lang_box div[data-baseweb="select"] {
    width: 100% !important;
    max-width: 100% !important;
    box-sizing: border-box !important;
}

/* Lost & Found: ganze Anzeige als Karte, Buttons und Zeit liegen sauber innerhalb */
div[class*="st-key-lfcard_"] {
    box-sizing: border-box !important;
    width: 100% !important;
    max-width: 100% !important;
    overflow: hidden !important;
    background-color: #FFFDF7;
    color: #111111;
    border: 2px solid #111111;
    border-radius: 22px;
    padding: 16px 18px 16px 18px;
    box-shadow: 4px 4px 0px #111111;
    margin-bottom: 14px;
    gap: 0.35rem !important;
}
/* Eigene Beiträge: gelber Hintergrund & pinker Schatten zum schnellen Erkennen */
div[class*="st-key-lfcard_own_"] {
    background-color: #FFF6CC;
    box-shadow: 4px 4px 0px #F49AC2;
}

/* Ensure Streamlit's inner wrappers never exceed the padded card content width */
div[class*="st-key-lfcard_"] > div[data-testid="stElementContainer"],
div[class*="st-key-lfcard_"] div[data-testid="stMarkdown"],
div[class*="st-key-lfcard_"] div[data-testid="stMarkdownContainer"] {
    box-sizing: border-box !important;
    width: 100% !important;
    max-width: 100% !important;
    min-width: 0 !important;
}

.lf-card-body {
    box-sizing: border-box;
    width: 100%;
    max-width: 100%;
    padding-bottom: 4px;
}

.lf-meta-row {
    box-sizing: border-box;
    display: grid;
    grid-template-columns: auto minmax(0, 1fr);
    align-items: center;
    gap: 8px;
    width: 100%;
    max-width: 100%;
}

.lf-badges-left {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 4px;
    min-width: 0;
}

.lf-time-author {
    box-sizing: border-box;
    font-size: 0.78rem;
    font-weight: 700;
    color: #111111;
    justify-self: end;
    text-align: right;
    max-width: 100%;
    overflow-wrap: break-word;
    word-break: break-word;
    padding-right: 2px;
}

/* Force right alignment and compact pill styling for "Gefunden" inside Lost & Found cards */
div[class*="st-key-lfcard_"] div[data-testid="stElementContainer"]:has(div[class*="st-key-btn_found_"]),
div[class*="st-key-lfcard_"] div[class*="st-key-btn_found_"] {
    box-sizing: border-box !important;
    display: flex !important;
    flex-direction: row !important;
    justify-content: flex-end !important;
    align-items: center !important;
    width: 100% !important;
    max-width: 100% !important;
    margin-top: 4px !important;
}
div[class*="st-key-btn_found_"] > div,
div[class*="st-key-btn_found_"] div.stButton {
    width: auto !important;
    flex: 0 0 auto !important;
}
div[class*="st-key-btn_found_"] button {
    width: auto !important;
    transform: none !important;
    border-radius: 999px !important;
    padding: 3px 10px !important;
    min-height: 0 !important;
    height: auto !important;
    font-size: 0.75rem !important;
    line-height: 1.2 !important;
    box-shadow: 2px 2px 0px #F8BBD8 !important;
}
div[class*="st-key-btn_found_"] button[kind="primary"] {
    background-color: #F9DF74 !important;
    color: #111111 !important;
    box-shadow: 2px 2px 0px #111111 !important;
}

.ticket-wrapper {
    background-color: #F9DF74;
    border: 2.5px solid #111111;
    border-radius: 26px;
    padding: 14px;
    margin-bottom: 14px;
    box-shadow: 4px 4px 0px #111111;
}

.ticket-inner {
    background-color: #FFFDF7;
    color: #111111;
    border: 2px solid #111111;
    border-radius: 20px;
    overflow: hidden;
    position: relative;
}

.legal-box {
    background-color: #FFFDF7;
    color: #111111;
    border: 2px solid #111111;
    border-radius: 20px;
    padding: 16px 18px;
    box-shadow: 3px 3px 0px #111111;
    margin-top: 10px;
    margin-bottom: 14px;
    font-size: 0.85rem;
    line-height: 1.5;
}

.proto-footer {
    margin-top: 24px;
    padding-top: 14px;
    border-top: 2px dashed #111111;
    font-size: 0.78rem;
    color: #111111;
    text-align: center;
}

/* Default / inactive black buttons */
div.stButton > button[kind="secondary"],
div.stFormSubmitButton > button[kind="secondary"] {
    background-color: #111111 !important;
    color: #FFFDF7 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 700 !important;
    border: 2px solid #111111 !important;
    border-radius: 999px !important;
    padding: 0.48rem 0.75rem !important;
    font-size: 0.84rem !important;
    box-shadow: 2.5px 2.5px 0px #F8BBD8 !important;
    transition: all 0.15s ease;
}
div.stButton > button[kind="secondary"]:hover,
div.stFormSubmitButton > button[kind="secondary"]:hover {
    background-color: #F9DF74 !important;
    color: #111111 !important;
    transform: translate(-1px, -1px);
    box-shadow: 3.5px 3.5px 0px #111111 !important;
}

/* Active / selected buttons stay yellow even when not hovered */
div.stButton > button[kind="primary"],
div.stButton > button[kind="primary"]:hover,
div.stButton > button[kind="primary"]:focus,
div.stButton > button[kind="primary"]:active {
    background-color: #F9DF74 !important;
    color: #111111 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 700 !important;
    border: 2px solid #111111 !important;
    border-radius: 999px !important;
    padding: 0.48rem 0.75rem !important;
    font-size: 0.84rem !important;
    box-shadow: 3.5px 3.5px 0px #111111 !important;
}

/* Toggle switches in pink (#F8BBD8) instead of red */
div[data-testid="stToggle"] input[type="checkbox"]:checked + div,
div[data-baseweb="checkbox"] input:checked + div {
    background-color: #F8BBD8 !important;
    border-color: #111111 !important;
}
div[data-testid="stToggle"] div[role="switch"][aria-checked="true"] {
    background-color: #F8BBD8 !important;
    border: 2px solid #111111 !important;
}
div[data-testid="stToggle"] div[role="switch"] > div {
    background-color: #FFFDF7 !important;
    border: 1.5px solid #111111 !important;
}

div[data-baseweb="input"] > div {
    border: 2px solid #111111 !important;
    border-radius: 14px !important;
    background-color: #FFFDF7 !important;
    color: #111111 !important;
}
div[data-baseweb="input"] input {
    color: #111111 !important;
    background-color: #FFFDF7 !important;
}
div[data-baseweb="select"] > div {
    border: 2px solid #111111 !important;
    border-radius: 14px !important;
    background-color: #FFFDF7 !important;
    color: #111111 !important;
}

/* Multiselect tags in pink (#F8BBD8) instead of red */
span[data-baseweb="tag"] {
    background-color: #F8BBD8 !important;
    color: #111111 !important;
    border: 1.5px solid #111111 !important;
    border-radius: 999px !important;
    font-weight: 700 !important;
}
span[data-baseweb="tag"] span,
span[data-baseweb="tag"] svg {
    color: #111111 !important;
    fill: #111111 !important;
}
</style>
""",
    unsafe_allow_html=True,
)

# --- WAVY 'M' LOGO SVG & YELLOW BANNER ---
LOGO_SVG = """
<svg width="52" height="26" viewBox="0 0 64 32" fill="none" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:0 auto;">
  <path d="M5 24 C10 8, 18 8, 25 18 C31 25, 38 6, 47 8 C54 10, 56 22, 59 25"
        stroke="#181818" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
"""

WAVE_BOTTOM_SVG = """
<div class="eventmate-wave-wrap">
  <svg width="100%" height="18" viewBox="0 0 480 18" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
    <path d="M0,0 L480,0 L480,8 C440,17 400,-1 360,8 C320,17 280,-1 240,8 C200,17 160,-1 120,8 C80,17 40,-1 0,8 Z"
          fill="#F9DF74" />
    <path d="M0,8 C40,-1 80,17 120,8 C160,-1 200,17 240,8 C280,-1 320,17 360,8 C400,-1 440,17 480,8"
          fill="none" stroke="#181818" stroke-width="2.5" />
  </svg>
</div>
"""


def esc(val):
    return html.escape(str(val)) if val is not None else ""


# --- SPRACHEN / LANGUAGES ---
LANGUAGES = {"de": "Deutsch", "en": "Englisch", "fr": "Französisch", "es": "Spanisch"}

TRANSLATIONS = {
    "de": {
        "nav_home": "🏠 Home",
        "nav_ticket": "🎟️ My Ticket",
        "nav_map": "🗺️ Event-Map",
        "nav_crew": "🛸 My Crew",
        "nav_found": "🔎 Lost and Found",
        "nav_settings": "⚙️ Einstellungen",
        "settings_sticker": "EINSTELLUNGEN",
        "settings_title": "App-Einstellungen",
        "settings_intro": "Verwalte Sprache, Benachrichtigungen, Crew-Sichtbarkeit und dein Ticket.",
        "notif_heading": "Benachrichtigungen",
        "language_label": "Sprache",
        "toggle_crew": "Crew-Sammelrufe anzeigen",
        "toggle_news": "Live-News & Gelände-Hinweise (Wasser, Toiletten)",
        "toggle_timetable": "Timetable- & Set-Erinnerungen",
        "profile_heading": "Profil & Sichtbarkeit",
        "name": "Name",
        "ticket_code": "Ticket-Code",
        "toggle_share_loc": "Standort für Crew sichtbar halten",
        "back_home": "← Zurück zu Home",
        "account_heading": "Konto & Sitzung",
        "logout": "Abmelden",
    },
    "en": {
        "nav_home": "🏠 Home",
        "nav_ticket": "🎟️ My Ticket",
        "nav_map": "🗺️ Event Map",
        "nav_crew": "🛸 My Crew",
        "nav_found": "🔎 Lost and Found",
        "nav_settings": "⚙️ Settings",
        "settings_sticker": "SETTINGS",
        "settings_title": "App Settings",
        "settings_intro": "Manage language, notifications, crew visibility and your ticket.",
        "notif_heading": "Notifications",
        "language_label": "Language",
        "toggle_crew": "Show crew meetup calls",
        "toggle_news": "Live news & venue updates (water, toilets)",
        "toggle_timetable": "Timetable & set reminders",
        "profile_heading": "Profile & Visibility",
        "name": "Name",
        "ticket_code": "Ticket code",
        "toggle_share_loc": "Keep my location visible to my crew",
        "back_home": "← Back to Home",
        "account_heading": "Account & Session",
        "logout": "Log out",
    },
    "fr": {
        "nav_home": "🏠 Accueil",
        "nav_ticket": "🎟️ Mon billet",
        "nav_map": "🗺️ Plan du site",
        "nav_crew": "🛸 Ma crew",
        "nav_found": "🔎 Objets trouvés",
        "nav_settings": "⚙️ Paramètres",
        "settings_sticker": "PARAMÈTRES",
        "settings_title": "Paramètres de l'app",
        "settings_intro": "Gère la langue, les notifications, la visibilité pour ta crew et ton billet.",
        "notif_heading": "Notifications",
        "language_label": "Langue",
        "toggle_crew": "Afficher les appels de rassemblement",
        "toggle_news": "Infos live & conseils sur le site (eau, toilettes)",
        "toggle_timetable": "Rappels du programme & des concerts",
        "profile_heading": "Profil & visibilité",
        "name": "Nom",
        "ticket_code": "Code du billet",
        "toggle_share_loc": "Rendre ma position visible pour ma crew",
        "back_home": "← Retour à l'accueil",
        "account_heading": "Compte & session",
        "logout": "Se déconnecter",
    },
    "es": {
        "nav_home": "🏠 Inicio",
        "nav_ticket": "🎟️ Mi entrada",
        "nav_map": "🗺️ Mapa del evento",
        "nav_crew": "🛸 Mi crew",
        "nav_found": "🔎 Objetos perdidos",
        "nav_settings": "⚙️ Ajustes",
        "settings_sticker": "AJUSTES",
        "settings_title": "Ajustes de la app",
        "settings_intro": "Gestiona el idioma, las notificaciones, la visibilidad para tu crew y tu entrada.",
        "notif_heading": "Notificaciones",
        "language_label": "Idioma",
        "toggle_crew": "Mostrar llamadas de reunión de la crew",
        "toggle_news": "Noticias en directo & avisos del recinto (agua, baños)",
        "toggle_timetable": "Recordatorios del programa & de los conciertos",
        "profile_heading": "Perfil & visibilidad",
        "name": "Nombre",
        "ticket_code": "Código de entrada",
        "toggle_share_loc": "Mantener mi ubicación visible para mi crew",
        "back_home": "← Volver al inicio",
        "account_heading": "Cuenta & sesión",
        "logout": "Cerrar sesión",
    },
}


def t(key):
    lang = st.session_state.get("language", "de")
    return TRANSLATIONS.get(lang, TRANSLATIONS["de"]).get(key, TRANSLATIONS["de"].get(key, key))


# --- DEFAULT FESTIVAL TIMEPLAN (Simulated event clock: 18:30) ---
DEFAULT_SCHEDULE = [
    {"id": "act-1", "time": "13:30", "stage": "Gate Süd", "act": "Einlass & Bändchen-Check", "note": "Schnellster Eingang vor 14:30", "status": "done"},
    {"id": "act-2", "time": "14:30", "stage": "Sunset Terrace", "act": "Warm-Up DJ Set", "note": "Sonnencreme & Wasser offen", "status": "done"},
    {"id": "act-3", "time": "16:15", "stage": "Park Stage", "act": "Mila & The Waves", "note": "Indie / Synth-Pop im Grünen", "status": "done"},
    {"id": "act-4", "time": "17:45", "stage": "Sunset Terrace", "act": "Golden Hour Acoustic", "note": "Entspannter Sound vor dem Abend", "status": "done"},
    {"id": "act-5", "time": "18:30", "stage": "Bühne", "act": "Klangkollektiv Live • JETZT 🔥", "note": "Hauptbühne – gut besucht", "status": "live"},
    {"id": "act-6", "time": "20:30", "stage": "Bühne", "act": "Nachtlicht Echo • ALS NÄCHSTES ⏭️", "note": "Jacke mitnehmen – wird frischer", "status": "upcoming"},
    {"id": "act-7", "time": "21:30", "stage": "Park Stage", "act": "Midnight Synth Sessions", "note": "Tiefere Beats bis spät", "status": "upcoming"},
    {"id": "act-8", "time": "22:15", "stage": "Bühne", "act": "Closing Set & Lichtshow", "note": "Shuttlebusse fahren bis 01:00 Uhr", "status": "upcoming"},
]

# --- SESSION STATE INITIALIZATION ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_name" not in st.session_state:
    st.session_state.user_name = "Maya"
if "ticket_id" not in st.session_state:
    st.session_state.ticket_id = ""
if "festival_name" not in st.session_state:
    st.session_state.festival_name = "STUTTGART SUNSET SESSIONS"
if "crew_label" not in st.session_state:
    st.session_state.crew_label = "Meine Crew"
if "active_page" not in st.session_state:
    st.session_state.active_page = "🏠 Home"
if "show_full_schedule" not in st.session_state:
    st.session_state.show_full_schedule = False
if "schedule_items" not in st.session_state:
    st.session_state.schedule_items = [dict(item) for item in DEFAULT_SCHEDULE]
if "saved_act_ids" not in st.session_state:
    st.session_state.saved_act_ids = []
if "cookie_consent" not in st.session_state:
    st.session_state.cookie_consent = None  # None = pop-up visible, "yes" or "no"
if "active_legal_section" not in st.session_state:
    st.session_state.active_legal_section = None
if "notif_crew_calls" not in st.session_state:
    st.session_state.notif_crew_calls = True
if "notif_timetable" not in st.session_state:
    st.session_state.notif_timetable = True
if "notif_live_news" not in st.session_state:
    st.session_state.notif_live_news = True
if "language" not in st.session_state:
    st.session_state.language = "de"
if "share_crew_location" not in st.session_state:
    st.session_state.share_crew_location = True
if "friends" not in st.session_state:
    st.session_state.friends = [
        {
            "name": "Lina",
            "ticket_code": "EM-4821",
            "spot": "Foodtrucks",
            "last_seen": "Gerade eben",
            "status": "Holt vegane Bowls & Pommes",
            "x": 360,
            "y": 178,
        },
        {
            "name": "Tom",
            "ticket_code": "EM-1904",
            "spot": "Bühne",
            "last_seen": "Vor 3 Min.",
            "status": "Steht links vor der Main Stage",
            "x": 215,
            "y": 145,
        },
        {
            "name": "Sara",
            "ticket_code": "EM-7350",
            "spot": "Wasser",
            "last_seen": "Vor 1 Min.",
            "status": "Füllt Trinkflasche auf",
            "x": 355,
            "y": 308,
        },
    ]
if "meetup_alert" not in st.session_state:
    st.session_state.meetup_alert = None
if "lost_found_items" not in st.session_state:
    st.session_state.lost_found_items = [
        {
            "type": "GEFUNDEN",
            "title": "Schwarze Powerbank mit USB-C Kabel",
            "location": "Abgegeben bei: Awareness-Team",
            "author": "Lina",
            "time": "Vor 18 Min.",
            "img_b64": None,
        },
        {
            "type": "GESUCHT",
            "title": "Silberne Sonnenbrille im Etui",
            "location": "Zuletzt gesehen: Nähe Foodtrucks",
            "author": "Tom",
            "time": "Vor 35 Min.",
            "img_b64": None,
        },
    ]
if "lf_found_open" not in st.session_state:
    st.session_state.lf_found_open = None  # ID der Meldung, deren "Gefunden"-Formular offen ist
for _lf_index, _lf_item in enumerate(st.session_state.lost_found_items):
    _lf_item.setdefault("id", f"demo-{_lf_index}")

# --- EXAMPLE DIRECTORY FOR TICKET CODES (SIMULATED CREW LOOKUP) ---
KNOWN_DEMO_TICKETS = {
    "EM-2041": ("Jonas K.", "Bühne", "Wartet am linken Wellenbrecher"),
    "EM-3319": ("Jonas M.", "Foodtrucks", "Steht bei den Pommes"),
    "EM-5510": ("Mira", "Camping / Zelt", "Holt kurz eine Jacke"),
    "EM-8842": ("Noah", "Wasser", "Füllt Flaschen auf"),
}

# --- SPOTS MATCHING THE EXACT EVENTKARTE (with safe friend offsets) ---
SPOTS = [
    {
        "name": "Camping / Zelt",
        "category": "Camping",
        "walk_min": 6,
        "meters": 450,
        "x": 110,
        "y": 130,
        "friend_offset": (45, 45),
        "info": "Zeltplatz West & Schließfächer. Beleuchtete Wege auch nachts.",
        "status": "6 Min. entfernt",
        "badge_bg": "#F9DF74",
    },
    {
        "name": "Bühne",
        "category": "Bühne",
        "walk_min": 4,
        "meters": 300,
        "x": 265,
        "y": 95,
        "friend_offset": (-50, 50),
        "info": "Main Stage – Live-Programm ab 14:30 Uhr. Beste Sicht im Mittelbereich.",
        "status": "LIVE JETZT",
        "badge_bg": "#F8BBD8",
    },
    {
        "name": "Foodtrucks",
        "category": "Essen & Trinken",
        "walk_min": 4,
        "meters": 290,
        "x": 405,
        "y": 125,
        "friend_offset": (-45, 53),
        "info": "Vegane Bowls (9,50 €), Burger (11,00 €), Pizza (10,00 €) & Crêpes (5,00 €).",
        "status": "4 Min. • ~5 Min. Wartezeit",
        "badge_bg": "#F9DF74",
    },
    {
        "name": "Toiletten",
        "category": "Toiletten",
        "walk_min": 3,
        "meters": 220,
        "x": 108,
        "y": 270,
        "friend_offset": (45, 45),
        "info": "Sanitäranlagen, barrierefreie Kabinen & Handwaschstationen.",
        "status": "3 Min. • Frei",
        "badge_bg": "#F9DF74",
    },
    {
        "name": "Wasser",
        "category": "Wasser",
        "walk_min": 2,
        "meters": 150,
        "x": 410,
        "y": 265,
        "friend_offset": (-55, 43),
        "info": "Kostenlose Trinkwasser-Station zum Auffüllen faltbarer Flaschen bis 0,5l.",
        "status": "2 Min. • Gratis",
        "badge_bg": "#F9DF74",
    },
    {
        "name": "Awareness-Team",
        "category": "Sicherheit & Hilfe",
        "walk_min": 3,
        "meters": 210,
        "x": 155,
        "y": 405,
        "friend_offset": (45, -35),
        "info": "Safe-Space-Punkt auf dem Gelände. Im Notfall immer 112 / 110 wählen!",
        "status": "24/7",
        "badge_bg": "#F8BBD8",
    },
    {
        "name": "Notausgang",
        "category": "Sicherheit & Hilfe",
        "walk_min": 2,
        "meters": 160,
        "x": 385,
        "y": 395,
        "friend_offset": (-45, -35),
        "info": "Notausgang Süd-Ost & Weg zum Shuttle.",
        "status": "2 Min. • Frei",
        "badge_bg": "#F9DF74",
    },
]

# --- GEGENSTANDS-KATEGORIEN FÜR LOST & FOUND FILTER (Stichwort-Erkennung im Titel) ---
LF_ITEM_CATEGORIES = {
    "Powerbank & Kabel": ["powerbank", "ladekabel", "kabel", "usb", "ladegerät"],
    "Handy": ["handy", "smartphone", "iphone", "telefon"],
    "Brille": ["brille"],
    "Tasche & Beutel": ["tasche", "beutel", "rucksack", "bauchtasche"],
    "Schlüssel": ["schlüssel"],
    "Geldbeutel & Karten": ["geldbeutel", "portemonnaie", "geldbörse", "karte", "ausweis"],
    "Kleidung": ["jacke", "pulli", "hoodie", "mütze", "cap", "shirt", "schal"],
    "Trinkflasche": ["flasche"],
}

CATEGORY_COLORS = {
    "Camping": "#F9DF74",
    "Bühne": "#F8BBD8",
    "Essen & Trinken": "#F9DF74",
    "Toiletten": "#95AC6A",
    "Wasser": "#B6C7E8",
    "Sicherheit & Hilfe": "#F8BBD8",
}


def calculate_distance(spot1, spot2):
    dx = (spot1["x"] - spot2["x"]) * 0.5
    dy = (spot1["y"] - spot2["y"]) * 0.5
    meters = int(math.sqrt(dx**2 + dy**2))
    minutes = max(1, round(meters / 75))
    return meters, minutes


def render_cookie_popup():
    st.markdown(
        """
        <div class="cookie-popup-card">
            <span class="sticker-yellow">🍪 COOKIE- &amp; PROTOTYP-HINWEIS</span>
            <h3 style="margin:6px 0 6px 0; color:#111111;">Cookies &amp; Sitzungsdaten für diesen Hochschul-Prototyp?</h3>
            <p style="margin:0 0 8px 0; font-size:0.88rem; color:#111111;">
                <b>Wichtiger Hinweis:</b> Dies ist ein <b>nicht-kommerzielles Hochschulprojekt</b> zu Testzwecken (kein echtes Event, keine realen Tickets, keine Datenbank).
            </p>
            <p style="margin:0; font-size:0.84rem; color:#111111;">
                Für den Testbetrieb werden temporäre Sitzungsdaten (<code>st.session_state</code>) im Browser verwendet. Bitte gib keine echten persönlichen oder sensiblen Daten ein.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns(2)
    with c1:
        if st.button("Ja", use_container_width=True, key="cookie_popup_yes"):
            st.session_state.cookie_consent = "yes"
            st.rerun()
    with c2:
        if st.button("Nein", use_container_width=True, key="cookie_popup_no"):
            st.session_state.cookie_consent = "no"
            st.rerun()


def render_legal_footer():
    st.markdown(
        """
        <div class="proto-footer">
            <b>Nicht-kommerzielles Hochschulprojekt (Test-Prototyp)</b><br>
            Rechtliche Hinweise &amp; Testbetrieb • Kontakt: <code>prototyp@eventmate-beispiel.example</code>
        </div>
        """,
        unsafe_allow_html=True,
    )

    f1, f2, f3, f4 = st.columns(4)
    with f1:
        if st.button("Impressum", use_container_width=True, key="btn_legal_impressum"):
            st.session_state.active_legal_section = (
                None if st.session_state.active_legal_section == "impressum" else "impressum"
            )
            st.rerun()
    with f2:
        if st.button("Datenschutz", use_container_width=True, key="btn_legal_datenschutz"):
            st.session_state.active_legal_section = (
                None if st.session_state.active_legal_section == "datenschutz" else "datenschutz"
            )
            st.rerun()
    with f3:
        if st.button("AGB", use_container_width=True, key="btn_legal_agb"):
            st.session_state.active_legal_section = (
                None if st.session_state.active_legal_section == "agb" else "agb"
            )
            st.rerun()
    with f4:
        if st.button("🍪 Cookies", use_container_width=True, key="btn_reopen_cookies"):
            st.session_state.cookie_consent = None
            st.rerun()

    sec = st.session_state.active_legal_section
    if sec == "impressum":
        st.markdown(
            """
            <div class="legal-box">
                <span class="sticker-yellow">HOCHSCHULPROJEKT • IMPRESSUM</span>
                <h4 style="margin:6px 0 4px 0;">Impressum</h4>
                <p style="margin:0 0 6px 0;">
                    <b>Hinweis:</b> Diese Web-App ist ein nicht-kommerzielles Hochschulprojekt zu Testzwecken und kein echtes kommerzielles Angebot.
                </p>
                <p style="margin:0 0 6px 0;">
                    <b>Projektangaben:</b><br>
                    Studierendenprojekt „EventMate“ – Hochschul-Prototyp<br>
                    Musterhochschule • Beispielstraße 12 • 00000 Musterstadt
                </p>
                <p style="margin:0;">
                    <b>Kontakt:</b> <code>prototyp@eventmate-beispiel.example</code>
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    elif sec == "datenschutz":
        consent_label = (
            "Ja"
            if st.session_state.cookie_consent == "yes"
            else ("Nein" if st.session_state.cookie_consent == "no" else "Noch nicht gewählt")
        )
        st.markdown(
            f"""
            <div class="legal-box">
                <span class="sticker-sage">DATENSCHUTZ</span>
                <h4 style="margin:6px 0 4px 0;">Datenschutzhinweise</h4>
                <p style="margin:0 0 6px 0;">
                    <b>1. Nur temporäre Sitzungsdaten (<code>st.session_state</code>):</b> Eingaben wie Name, Ticket-Code, Crew-Einträge oder Lost-&amp;-Found-Meldungen bleiben nur vorübergehend in deiner aktuellen Browser-Sitzung erhalten. Es gibt keine persistente Datenbank; beim Neuladen oder Schließen des Tabs werden die Daten verworfen.
                </p>
                <p style="margin:0 0 6px 0;">
                    <b>2. Keine sensiblen Daten eingeben:</b> Bitte nutze im Testbetrieb ausschließlich Testdaten und keine echten persönlichen oder sensiblen Informationen.
                </p>
                <p style="margin:0 0 6px 0;">
                    <b>3. Hosting &amp; Schriften:</b> Beim Aufruf werden technisch notwendige Verbindungsdaten durch Streamlit sowie beim Laden der Schriftarten (<i>Google Fonts: Anton &amp; Space Grotesk</i>) verarbeitet.
                </p>
                <p style="margin:0;">
                    <b>Cookie-Auswahl:</b> {esc(consent_label)} • Kontakt: <code>prototyp@eventmate-beispiel.example</code>
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    elif sec == "agb":
        st.markdown(
            """
            <div class="legal-box">
                <span class="sticker-pink">NUTZUNGSBEDINGGEN</span>
                <h4 style="margin:6px 0 4px 0;">AGB / Nutzungsbedingungen</h4>
                <p style="margin:0 0 6px 0;">
                    <b>1. Testzweck:</b> Diese Anwendung ist ein nicht-kommerzieller Hochschul-Prototyp zu Testzwecken. Es werden keine realen Tickets verkauft oder ausgestellt.
                </p>
                <p style="margin:0 0 6px 0;">
                    <b>2. Keine echten Sicherheits- oder Notfalldienste:</b> Standort-, Crew- und Sicherheitsfunktionen sind im Prototyp simuliert und ersetzen keine echten Notrufe. Im Notfall immer <b>112</b> oder <b>110</b> wählen.
                </p>
                <p style="margin:0;">
                    <b>3. Nutzung:</b> Die Nutzung erfolgt unentgeltlich und unverbindlich im Rahmen des Hochschulprojekts.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_exact_eventkarte(friends_list, highlight_spot_name=None):
    spots_json = json.dumps(SPOTS)
    friends_json = json.dumps(friends_list)
    highlight_json = json.dumps(highlight_spot_name)

    html_code = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">
    <style>
      * {{ box-sizing: border-box; user-select: none; }}
      body {{
        margin: 0;
        padding: 0;
        background: transparent;
        font-family: 'Space Grotesk', sans-serif;
      }}
      .map-card {{
        position: relative;
        border: 2px solid #181818;
        border-radius: 24px;
        overflow: hidden;
        background: #B8CE7E;
        height: 465px;
        cursor: grab;
      }}
      .map-card:active {{
        cursor: grabbing;
      }}
      svg {{
        width: 100%;
        height: 100%;
        display: block;
      }}
      .zoom-controls {{
        position: absolute;
        top: 10px;
        right: 10px;
        display: flex;
        flex-direction: column;
        gap: 5px;
        z-index: 10;
      }}
      .zoom-btn {{
        width: 32px;
        height: 32px;
        border-radius: 10px;
        border: 2px solid #181818;
        background: #FFFDF7;
        color: #181818;
        font-weight: 700;
        font-size: 16px;
        cursor: pointer;
        box-shadow: 2px 2px 0px #181818;
      }}
      .zoom-btn:hover {{
        background: #F9DF74;
      }}
      .popup-box {{
        position: absolute;
        bottom: 10px;
        left: 10px;
        right: 10px;
        background: #FFFDF7;
        border: 2px solid #181818;
        border-radius: 18px;
        padding: 11px 14px;
        box-shadow: 3px 3px 0px #181818;
        display: none;
        z-index: 20;
      }}
      .clickable {{ cursor: pointer; }}
    </style>
    </head>
    <body>
      <div class="map-card" id="mapCard">
        <div class="zoom-controls">
          <button class="zoom-btn" onclick="zoomMap(0.25)" title="Reinzoomen">+</button>
          <button class="zoom-btn" onclick="zoomMap(-0.25)" title="Rauszoomen">−</button>
          <button class="zoom-btn" onclick="resetMap()" title="Reset" style="font-size:12px;">⟲</button>
        </div>

        <svg id="mapSvg" viewBox="0 0 500 475" xmlns="http://www.w3.org/2000/svg">
          <g id="viewport">
            <rect x="-120" y="-120" width="740" height="715" fill="#B8CE7E" />
            <path d="M 10,165 L 490,265 L 490,325 L 10,225 Z" fill="#FBF6EA" />

            <g fill="#7C984A" stroke="#181818" stroke-width="2.2">
              <path d="M25,40 C15,40 12,24 26,20 C32,8 52,10 56,22 C70,22 72,38 60,44 C64,56 48,62 40,54 C30,60 18,52 25,40 Z"/>
              <path d="M355,32 C345,32 344,18 356,15 C362,5 378,7 382,17 C394,17 395,31 384,36 C386,46 372,50 366,43 C358,48 348,41 355,32 Z"/>
              <path d="M445,75 C435,75 434,60 446,56 C452,45 470,47 474,58 C486,58 488,73 476,78 C479,89 464,94 457,86 C448,92 438,85 445,75 Z"/>
              <path d="M22,200 C12,200 10,185 23,181 C29,170 46,172 50,183 C62,183 64,198 52,203 C55,213 40,218 33,210 C24,215 15,208 22,200 Z"/>
              <path d="M180,215 C170,215 168,200 181,196 C187,185 204,187 208,198 C220,198 222,213 210,218 C213,228 198,233 191,225 C182,230 173,223 180,215 Z"/>
              <path d="M445,205 C435,205 434,190 446,186 C452,175 470,177 474,188 C486,188 488,203 476,208 C479,219 464,224 457,216 C448,222 438,215 445,205 Z"/>
              <path d="M25,355 C15,355 12,339 26,335 C32,323 52,325 56,337 C70,337 72,353 60,359 C64,371 48,377 40,369 C30,375 18,367 25,355 Z"/>
              <path d="M245,350 C235,350 234,335 246,331 C252,320 270,322 274,333 C286,333 288,348 276,353 C279,364 264,369 257,361 C248,367 238,360 245,350 Z"/>
              <path d="M440,340 C430,340 429,325 441,321 C447,310 465,312 469,323 C481,323 483,338 471,343 C474,354 459,359 452,351 C443,357 433,350 440,340 Z"/>
              <path d="M35,445 C25,445 24,432 36,428 C42,418 58,420 62,430 C74,430 75,443 64,448 C66,458 52,462 46,455 C38,460 28,453 35,445 Z"/>
              <path d="M425,445 C415,445 414,432 426,428 C432,418 448,420 452,430 C464,430 465,443 454,448 C456,458 442,462 436,455 C428,460 418,453 425,445 Z"/>
            </g>

            <g stroke="#181818" stroke-width="1.6" stroke-linecap="round">
              <path d="M180,145 L177,139 M183,145 L183,137 M186,145 L189,139"/>
              <path d="M335,145 L332,139 M338,145 L338,137 M341,145 L344,139"/>
              <path d="M135,192 L132,186 M138,192 L138,184 M141,192 L144,186"/>
              <path d="M325,222 L322,216 M328,222 L328,214 M331,222 L334,216"/>
              <path d="M415,315 L412,309 M418,315 L418,307 M421,315 L424,309"/>
              <path d="M100,435 L97,429 M103,435 L103,427 M106,435 L109,429"/>
            </g>

            <g fill="none" stroke="#181818" stroke-width="2.4" stroke-dasharray="6,6" stroke-linecap="round">
              <path d="M 235,255 Q 175,215 125,155" />
              <path d="M 248,250 Q 252,190 262,135" />
              <path d="M 262,255 Q 325,210 385,155" />
              <path d="M 225,272 L 135,272" />
              <path d="M 272,270 L 385,268" />
              <path d="M 238,288 Q 205,345 165,385" />
              <path d="M 262,286 Q 315,340 365,382" />
            </g>

            <g transform="translate(178, 188)">
              <rect x="-34" y="-12" width="68" height="24" rx="12" fill="#FFFDF7" stroke="#181818" stroke-width="2" />
              <text x="0" y="4" text-anchor="middle" font-size="11" font-weight="700" fill="#181818">6 Min.</text>
            </g>
            <g transform="translate(322, 188)">
              <rect x="-34" y="-12" width="68" height="24" rx="12" fill="#FFFDF7" stroke="#181818" stroke-width="2" />
              <text x="0" y="4" text-anchor="middle" font-size="11" font-weight="700" fill="#181818">4 Min.</text>
            </g>
            <g transform="translate(318, 326)">
              <rect x="-34" y="-12" width="68" height="24" rx="12" fill="#FFFDF7" stroke="#181818" stroke-width="2" />
              <text x="0" y="4" text-anchor="middle" font-size="11" font-weight="700" fill="#181818">2 Min.</text>
            </g>

            <!-- 1. CAMPING / ZELT -->
            <g class="clickable" onclick="selectSpot('Camping / Zelt')" transform="translate(110, 118)">
              <polygon points="-38,8 -10,-22 28,-22 42,8" fill="#F8BBD8" stroke="#181818" stroke-width="2.2" stroke-linejoin="round"/>
              <polygon points="-38,8 -10,-22 6,8" fill="#F49AC2" stroke="#181818" stroke-width="2.2" stroke-linejoin="round"/>
              <line x1="-10" y1="-22" x2="-10" y2="-34" stroke="#181818" stroke-width="2"/>
              <polygon points="-10,-34 4,-29 -10,-24" fill="#F8BBD8" stroke="#181818" stroke-width="1.8"/>
              <rect x="-48" y="6" width="96" height="32" rx="16" fill="#F9DF74" stroke="#181818" stroke-width="2"/>
              <text x="0" y="20" text-anchor="middle" font-size="10.5" font-weight="700" fill="#181818">Camping /</text>
              <text x="0" y="32" text-anchor="middle" font-size="10.5" font-weight="700" fill="#181818">Zelt</text>
            </g>

            <!-- 2. BÜHNE -->
            <g class="clickable" onclick="selectSpot('Bühne')" transform="translate(262, 85)">
              <line x1="-12" y1="-44" x2="-16" y2="-52" stroke="#181818" stroke-width="2" stroke-linecap="round"/>
              <line x1="0" y1="-46" x2="0" y2="-55" stroke="#181818" stroke-width="2" stroke-linecap="round"/>
              <line x1="12" y1="-44" x2="16" y2="-52" stroke="#181818" stroke-width="2" stroke-linecap="round"/>
              <rect x="-54" y="-24" width="108" height="38" fill="#2A1B2E" stroke="#181818" stroke-width="2.2"/>
              <polygon points="-60,-24 0,-40 60,-24" fill="#F8BBD8" stroke="#181818" stroke-width="2.2" stroke-linejoin="round"/>
              <polygon points="-28,-22 -42,12 -14,12" fill="#F9DF74" opacity="0.85"/>
              <polygon points="0,-22 -14,12 14,12" fill="#F8BBD8" opacity="0.85"/>
              <polygon points="28,-22 14,12 42,12" fill="#F9DF74" opacity="0.85"/>
              <rect x="-36" y="10" width="72" height="26" rx="13" fill="#F8BBD8" stroke="#181818" stroke-width="2"/>
              <text x="0" y="27" text-anchor="middle" font-size="12" font-weight="700" fill="#181818">Bühne</text>
            </g>

            <!-- 3. FOODTRUCKS -->
            <g class="clickable" onclick="selectSpot('Foodtrucks')" transform="translate(405, 118)">
              <line x1="-8" y1="-42" x2="-12" y2="-49" stroke="#181818" stroke-width="2" stroke-linecap="round"/>
              <line x1="2" y1="-44" x2="2" y2="-52" stroke="#181818" stroke-width="2" stroke-linecap="round"/>
              <line x1="12" y1="-42" x2="16" y2="-49" stroke="#181818" stroke-width="2" stroke-linecap="round"/>
              <rect x="-34" y="-34" width="54" height="34" rx="5" fill="#F8BBD8" stroke="#181818" stroke-width="2.2"/>
              <path d="M 20,-24 L 36,-24 L 42,-10 L 42,0 L 20,0 Z" fill="#F8BBD8" stroke="#181818" stroke-width="2.2" stroke-linejoin="round"/>
              <rect x="-26" y="-24" width="38" height="14" fill="#FFFDF7" stroke="#181818" stroke-width="1.8"/>
              <circle cx="-18" cy="2" r="7" fill="#181818"/>
              <circle cx="28" cy="2" r="7" fill="#181818"/>
              <rect x="-48" y="10" width="96" height="26" rx="13" fill="#F9DF74" stroke="#181818" stroke-width="2"/>
              <text x="0" y="27" text-anchor="middle" font-size="11.5" font-weight="700" fill="#181818">Foodtrucks</text>
            </g>

            <!-- 4. TOILETTEN -->
            <g class="clickable" onclick="selectSpot('Toiletten')" transform="translate(96, 268)">
              <rect x="-34" y="-36" width="34" height="44" rx="4" fill="#FFFDF7" stroke="#181818" stroke-width="2.2"/>
              <rect x="0" y="-36" width="34" height="44" rx="4" fill="#F8BBD8" stroke="#181818" stroke-width="2.2"/>
              <circle cx="-17" cy="-21" r="4" fill="#181818"/>
              <rect x="-21" y="-15" width="8" height="12" rx="2" fill="#181818"/>
              <circle cx="17" cy="-21" r="4" fill="#181818"/>
              <polygon points="12,-15 22,-15 24,-4 10,-4" fill="#181818"/>
              <rect x="-44" y="6" width="88" height="26" rx="13" fill="#F9DF74" stroke="#181818" stroke-width="2"/>
              <text x="0" y="23" text-anchor="middle" font-size="11.5" font-weight="700" fill="#181818">Toiletten</text>
            </g>

            <!-- 5. WASSER -->
            <g class="clickable" onclick="selectSpot('Wasser')" transform="translate(412, 265)">
              <polygon points="-34,-26 0,-40 34,-26" fill="#C7D2FE" stroke="#181818" stroke-width="2.2" stroke-linejoin="round"/>
              <rect x="-30" y="-26" width="60" height="32" fill="#FFFDF7" stroke="#181818" stroke-width="2.2"/>
              <path d="M 0,-20 C 8,-10 10,-5 0,-3 C -10,-5 -8,-10 0,-20 Z" fill="#93C5FD" stroke="#181818" stroke-width="1.8"/>
              <rect x="-38" y="6" width="76" height="26" rx="13" fill="#F9DF74" stroke="#181818" stroke-width="2"/>
              <text x="0" y="23" text-anchor="middle" font-size="11.5" font-weight="700" fill="#181818">Wasser</text>
            </g>

            <!-- 6. AWARENESS-TEAM -->
            <g class="clickable" onclick="selectSpot('Awareness-Team')" transform="translate(152, 398)">
              <polygon points="-42,4 0,-28 42,4" fill="#F8BBD8" stroke="#181818" stroke-width="2.2" stroke-linejoin="round"/>
              <path d="M 0,-5 C -6,-11 -11,-6 -6,0 L 0,5 L 6,0 C 11,-6 6,-11 0,-5 Z" fill="#181818"/>
              <rect x="-56" y="4" width="112" height="32" rx="16" fill="#F9DF74" stroke="#181818" stroke-width="2"/>
              <text x="0" y="18" text-anchor="middle" font-size="10.5" font-weight="700" fill="#181818">Awareness-</text>
              <text x="0" y="30" text-anchor="middle" font-size="10.5" font-weight="700" fill="#181818">Team</text>
            </g>

            <!-- 7. NOTAUSGANG -->
            <g class="clickable" onclick="selectSpot('Notausgang')" transform="translate(388, 395)">
              <line x1="-8" y1="-34" x2="-12" y2="-41" stroke="#181818" stroke-width="2" stroke-linecap="round"/>
              <line x1="2" y1="-36" x2="2" y2="-44" stroke="#181818" stroke-width="2" stroke-linecap="round"/>
              <line x1="12" y1="-34" x2="16" y2="-41" stroke="#181818" stroke-width="2" stroke-linecap="round"/>
              <rect x="-32" y="-26" width="64" height="32" rx="4" fill="#FFFDF7" stroke="#181818" stroke-width="2.2"/>
              <rect x="-26" y="-21" width="52" height="22" fill="#95AC6A" stroke="#181818" stroke-width="1.5"/>
              <path d="M -12,-10 L 8,-10 M 3,-15 L 8,-10 L 3,-5" stroke="#FFFDF7" stroke-width="2.2" fill="none" stroke-linecap="round"/>
              <rect x="-48" y="6" width="96" height="26" rx="13" fill="#F9DF74" stroke="#181818" stroke-width="2"/>
              <text x="0" y="23" text-anchor="middle" font-size="11.5" font-weight="700" fill="#181818">Notausgang</text>
            </g>

            <!-- CENTER USER PIN: DU BIST HIER -->
            <g transform="translate(248, 268)">
              <path d="M 0,4 C -14,-12 -18,-22 -18,-30 A 18,18 0 1,1 18,-30 C 18,-22 14,-12 0,4 Z"
                    fill="#F49AC2" stroke="#181818" stroke-width="2.5"/>
              <circle cx="0" cy="-30" r="6.5" fill="#FFFDF7" stroke="#181818" stroke-width="2"/>
              <rect x="-48" y="8" width="96" height="26" rx="13" fill="#F8BBD8" stroke="#181818" stroke-width="2"/>
              <text x="0" y="25" text-anchor="middle" font-size="11.5" font-weight="700" fill="#181818">Du bist hier</text>
            </g>

            <g id="friendsLayer"></g>
          </g>
        </svg>

        <div class="popup-box" id="popupBox">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span id="popTitle" style="font-weight:700; font-size:15px;"></span>
            <button onclick="closePop()" style="background:#F8BBD8; border:2px solid #181818; border-radius:999px; padding:1px 8px; font-weight:700; cursor:pointer;">X</button>
          </div>
          <div id="popMeta" style="font-size:12px; font-weight:700; color:#181818; margin-top:2px;"></div>
          <div id="popDesc" style="font-size:12.5px; margin-top:4px; color:#181818;"></div>
        </div>
      </div>

      <!-- Bottom Legende Bar -->
      <div style="margin-top:8px; background:#FFFDF7; border:2px solid #181818; border-radius:999px; padding:7px 14px; display:flex; justify-content:space-between; align-items:center; font-size:11px; font-weight:700; color:#181818;">
        <span>Legende</span>
        <span>- - - Laufweg</span>
        <span>Gehzeit</span>
        <span><span style="display:inline-block; width:10px; height:10px; border-radius:50%; background:#F8BBD8; border:1.5px solid #181818; vertical-align:middle;"></span> Dein Standort</span>
      </div>

      <script>
        const spots = {spots_json};
        const friends = {friends_json};
        const initialHighlight = {highlight_json};

        const svgNS = "http://www.w3.org/2000/svg";
        const friendsLayer = document.getElementById("friendsLayer");

        friends.forEach(f => {{
          const g = document.createElementNS(svgNS, "g");
          g.setAttribute("transform", `translate(${{f.x}}, ${{f.y}})`);
          g.setAttribute("class", "clickable");

          const rect = document.createElementNS(svgNS, "rect");
          rect.setAttribute("x", "-32");
          rect.setAttribute("y", "-11");
          rect.setAttribute("width", "64");
          rect.setAttribute("height", "22");
          rect.setAttribute("rx", "11");
          rect.setAttribute("fill", "#181818");
          rect.setAttribute("stroke", "#F9DF74");
          rect.setAttribute("stroke-width", "1.8");

          const text = document.createElementNS(svgNS, "text");
          text.setAttribute("x", "0");
          text.setAttribute("y", "4");
          text.setAttribute("text-anchor", "middle");
          text.setAttribute("font-size", "10");
          text.setAttribute("font-weight", "700");
          text.setAttribute("fill", "#F9DF74");
          text.textContent = "🛸 " + f.name;

          g.appendChild(rect);
          g.appendChild(text);

          g.addEventListener("click", (e) => {{
            e.stopPropagation();
            const codeTag = f.ticket_code ? ` [${{f.ticket_code}}]` : "";
            openPop(`${{f.name}}${{codeTag}} (${{f.last_seen}})`, `Ort: ${{f.spot}}`, f.status);
          }});
          friendsLayer.appendChild(g);
        }});

        function selectSpot(name) {{
          const s = spots.find(item => item.name === name);
          if (!s) return;
          openPop(
            `${{s.name}}`,
            `${{s.walk_min}} Min. (~${{s.meters}}m) von deinem Standort • ${{s.status}}`,
            s.info
          );
        }}

        function openPop(title, meta, desc) {{
          document.getElementById("popTitle").innerText = title;
          document.getElementById("popMeta").innerText = meta;
          document.getElementById("popDesc").innerText = desc;
          document.getElementById("popupBox").style.display = "block";
        }}

        function closePop() {{
          document.getElementById("popupBox").style.display = "none";
        }}

        if (initialHighlight) {{
          selectSpot(initialHighlight);
        }}

        let scale = 1, panX = 0, panY = 0, isDragging = false, startX = 0, startY = 0;
        const viewport = document.getElementById("viewport");
        const card = document.getElementById("mapCard");

        function applyTransform() {{
          viewport.setAttribute("transform", `translate(${{panX}}, ${{panY}}) scale(${{scale}})`);
        }}
        function zoomMap(d) {{
          scale = Math.min(2.4, Math.max(0.85, scale + d));
          applyTransform();
        }}
        function resetMap() {{
          scale = 1; panX = 0; panY = 0;
          applyTransform();
          closePop();
        }}

        card.addEventListener("wheel", e => {{
          e.preventDefault();
          zoomMap(e.deltaY < 0 ? 0.15 : -0.15);
        }});
        card.addEventListener("mousedown", e => {{
          isDragging = true;
          startX = e.clientX - panX;
          startY = e.clientY - panY;
        }});
        window.addEventListener("mousemove", e => {{
          if (!isDragging) return;
          panX = e.clientX - startX;
          panY = e.clientY - startY;
          applyTransform();
        }});
        window.addEventListener("mouseup", () => isDragging = false);

        card.addEventListener("touchstart", e => {{
          if (e.touches.length === 1) {{
            isDragging = true;
            startX = e.touches[0].clientX - panX;
            startY = e.touches[0].clientY - panY;
          }}
        }});
        card.addEventListener("touchmove", e => {{
          if (!isDragging || e.touches.length !== 1) return;
          panX = e.touches[0].clientX - startX;
          panY = e.touches[0].clientY - startY;
          applyTransform();
        }});
        card.addEventListener("touchend", () => isDragging = false);
      </script>
    </body>
    </html>
    """
    components.html(html_code, height=520, scrolling=False)


def make_fake_qr_svg(seed_text):
    """Dekorativer QR-Code-Lookalike – ausdrücklich nicht scanbar."""
    seed = sum(ord(ch) for ch in str(seed_text))
    cells = []
    def finder(x, y, ox, oy):
        dx, dy = x - ox, y - oy
        if 0 <= dx < 7 and 0 <= dy < 7:
            return dx in (0, 6) or dy in (0, 6) or (2 <= dx <= 4 and 2 <= dy <= 4)
        return None
    for y in range(21):
        for x in range(21):
            v = finder(x, y, 0, 0)
            if v is None: v = finder(x, y, 14, 0)
            if v is None: v = finder(x, y, 0, 14)
            if v is None: v = ((x * 17 + y * 31 + seed * 7 + x*y*13) % 11) < 5
            if v:
                cells.append(f'<rect x="{x}" y="{y}" width="1" height="1" fill="#111111"/>')
    return ('<svg viewBox="-1 -1 23 23" aria-label="Dekorativer, nicht scanbarer QR-Code" '
            'style="width:132px;height:132px;background:#fff;padding:7px;border:2px solid #111;border-radius:10px;">'
            + ''.join(cells) + '</svg>')


def render_festival_ticket(user_name, ticket_id, festival_name):
    display_id = esc(ticket_id if ticket_id else "PASS")
    safe_name = esc(user_name)
    safe_festival = esc(festival_name)
    st.markdown(
        f"""
        <div class="ticket-wrapper">
          <div class="ticket-inner">
            <div style="padding:16px 18px 12px 18px; text-align:center;">
              <div>{LOGO_SVG}</div>
              <div style="font-weight:900; font-size:0.95rem; margin-top:2px;">{safe_festival}</div>
              <div style="font-family:'Anton', sans-serif; font-size:2rem; line-height:1; text-align:left; margin-top:10px;">
                FESTIVAL PASS
              </div>
              <div style="text-align:left; font-size:0.86rem; font-weight:700; color:#111111;">
                {safe_festival}
              </div>
            </div>
            <div style="height:22px; background:#F8BBD8; border-top:2px solid #111111; border-bottom:2px solid #111111;"></div>
            <div style="padding:10px 18px; display:flex; justify-content:space-between; font-size:0.82rem; font-weight:700; border-bottom:2px dashed #111111;">
              <span>Main Festival Day</span>
              <span>{display_id}</span>
            </div>
            <div style="padding:14px 18px 18px 18px;">
              <div style="font-size:0.88rem; font-weight:700;">
                Name: {safe_name}
              </div>
              <div style="font-size:0.86rem; margin-top:4px;">
                Ticket: {display_id}
              </div>
              <div style="display:flex; justify-content:center; margin-top:14px;">
                {make_fake_qr_svg(display_id)}
              </div>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================
# COOKIE POP-UP FIRST -> THEN START SCREEN
# ==========================================
if st.session_state.cookie_consent is None:
    render_cookie_popup()

# ==========================================
# STARTSCREEN: BANNER + NAME & TICKET-CODE
# ==========================================
elif not st.session_state.logged_in:
    st.markdown(
        f"""
        <div class="eventmate-banner">
            <div>{LOGO_SVG}</div>
            <div class="brand-title">EVENTMATE</div>
            <div style="font-size:0.9rem; font-weight:600; margin-top:2px;">Your event companion.</div>
        </div>
        {WAVE_BOTTOM_SVG}
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="brutal-card-yellow">
            <span class="sticker-pink">LIVE GUIDE</span>
            <div class="hero-title">FIND YOUR WAY,<br>KEEP THE VIBE.</div>
            <p style="margin-top:8px; font-size:0.95rem; color:#111111;">
                für Event-Orientierung: Essen, Toiletten, Gratis-Wasser, Crew Radar, Lost &amp; Found &amp; Laufwege (interaktiver Hochschul-Prototyp).
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="brutal-card">
            <span class="sticker-sage">TICKET CHECK-IN</span>
            <h3 style="margin:6px 0 4px 0;">🎟️ Ticket verknüpfen</h3>
            <p style="font-size:0.88rem; color:#111111; margin-bottom:0;">
                Verknüpfe dein Ticket, um dein Event, deinen Timetable und deine Crew zu sehen.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    name_input = st.text_input("Dein Name", placeholder="z. B. Maya", key="start_name")
    code_input = st.text_input(
        "Ticket-Code",
        placeholder="z. B. EM-1234",
        key="start_code",
    )
    if st.button("IN DIE APP STARTEN ⚡", use_container_width=True, key="btn_start_any"):
        st.session_state.logged_in = True
        st.session_state.user_name = name_input.strip() if name_input.strip() else "Maya"
        st.session_state.ticket_id = code_input.strip().upper() if code_input.strip() else "EM-1234"
        st.session_state.festival_name = "STUTTGART SUNSET SESSIONS"
        st.session_state.active_page = "🏠 Home"
        st.rerun()

# ==========================================
# LOGGED-IN APP (HOME • TICKET • MAP • CREW RADAR • FOUND • SETTINGS)
# ==========================================
else:
    st.markdown(
        f"""
        <div class="eventmate-banner" style="padding:14px 16px 6px 16px;">
            <div>{LOGO_SVG}</div>
            <div class="brand-title" style="font-size:1.85rem;">EVENTMATE</div>
            <div style="font-size:0.88rem; font-weight:600; margin-top:2px;">Your event companion.</div>
        </div>
        {WAVE_BOTTOM_SVG}
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class="brutal-card-festival">
            <span class="sticker-pink">TICKET-CODE: {esc(st.session_state.ticket_id)}</span>
            <h2 style="margin:10px 0 4px 0; color:#FFFDF7;">Hey {esc(st.session_state.user_name)} 👋</h2>
            <div style="font-size:0.9rem; font-weight:800; letter-spacing:0.5px; margin-top:6px; color:#F9DF74;">
                WILLKOMMEN ZU
            </div>
            <div class="hero-title" style="font-size:2.35rem; margin-top:4px; color:#FFFDF7;">
                STUTTGART<br>SUNSET SESSIONS
            </div>
            <div style="font-size:0.9rem; font-weight:700; margin-top:6px; color:#FFFDF7;">
                24. Juli 2027 • Killesberg, Stuttgart
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # (interne Seiten-ID, sichtbare Beschriftung, Button-Key)
    nav_items = [
        ("🏠 Home", t("nav_home"), "nav_home"),
        ("🎟️ Ticket", t("nav_ticket"), "nav_ticket"),
        ("🗺️ Map", t("nav_map"), "nav_map"),
        ("🛸 Crew", t("nav_crew"), "nav_crew"),
        ("🔎 Found", t("nav_found"), "nav_found"),
        ("⚙️ Settings", t("nav_settings"), "btn_open_settings"),
    ]
    nav_cols = st.columns(6)
    for col, (page_id, label, btn_key) in zip(nav_cols, nav_items):
        btn_type = "primary" if st.session_state.active_page == page_id else "secondary"
        with col:
            if st.button(label, use_container_width=True, key=btn_key, type=btn_type):
                st.session_state.active_page = page_id
                st.rerun()

    if st.session_state.meetup_alert and st.session_state.notif_crew_calls:
        st.markdown(
            f"""
            <div class="brutal-card-pink">
                <b>🚨 CREW RADAR CALL:</b> {esc(st.session_state.meetup_alert)}
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ------------------------------------------
    # VIEW 0: TICKET
    # ------------------------------------------
    if st.session_state.active_page == "🎟️ Ticket":
        render_festival_ticket(
            st.session_state.user_name,
            st.session_state.ticket_id,
            st.session_state.festival_name,
        )
        if st.button("🏠 ZUR STARTSEITE", use_container_width=True, key="btn_ticket_home"):
            st.session_state.active_page = "🏠 Home"
            st.rerun()

    # ------------------------------------------
    # VIEW 1: HOME DASHBOARD
    # ------------------------------------------
    elif st.session_state.active_page == "🏠 Home":
        if st.session_state.notif_live_news:
            st.markdown(
                """
                <div class="brutal-card-sage">
                    <span class="sticker-yellow">LIVE NEWS &amp; HINWEISE</span>
                    <div style="margin-top:6px; font-size:0.9rem; color:#111111;">
                        ⚠️ <b>Toiletten</b> aktuell kurz prüfen (~3 Min.) → <b>Wasser</b> gratis in der Nähe.<br>
                        💧 <b>Hitze-Tipp:</b> Gratis Trinkwasser an der <b>Wasser</b>-Station auffüllen.
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        # Outfit & Wetter-Check direkt unter News auf Home
        st.markdown(
            """
            <div class="brutal-card-blue">
                <span class="sticker-yellow">OUTFIT &amp; WETTER-CHECK</span>
                <h4 style="margin:6px 0 4px 0;">🧥 Was passt heute?</h4>
                <p style="font-size:0.88rem; margin:0; color:#111111;">
                    <b>Tagsüber 24°C Sonne</b> → T-Shirt, Sonnenbrille &amp; Sonnencreme.<br>
                    <b>Ab 21:00 Uhr 13°C &amp; Wind</b> → Leichte Jacke zum Umbinden &amp; bequeme Sneaker.<br>
                    <b>Taschen-Regel:</b> Max. DIN-A4 Bauchtasche / Beutel.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        saved_acts_list = [
            item
            for item in st.session_state.schedule_items
            if item["id"] in st.session_state.saved_act_ids and item.get("status") != "done"
        ]
        saved_summary_html = ""
        if saved_acts_list:
            names_joined = " • ".join(f"{esc(a['time'])} {esc(a['act'])}" for a in saved_acts_list)
            notify_hint = (
                "<div style='font-size:0.8rem;margin-top:4px;font-weight:700;'>🔔 Notify aktiv: Du bekommst einen Hinweis vor Start.</div>"
                if st.session_state.notif_timetable
                else "<div style='font-size:0.8rem;margin-top:4px;'>🔕 Timetable-Erinnerungen sind in Settings aus.</div>"
            )
            saved_summary_html = (
                f"<div style='margin-top:10px;padding-top:8px;border-top:1.5px dashed #111111;font-size:0.85rem;'>"
                f"<b>🔔 Notify vorgemerkt ({len(saved_acts_list)}):</b> {names_joined}{notify_hint}</div>"
            )

        st.markdown(
            f"""
            <div class="brutal-card">
                <span class="sticker-pink">WHAT'S NEXT • TIMETABLE (18:30 UHR)</span>
                <div style="margin-top:8px; padding-bottom:8px; border-bottom:1.5px dashed #111111;">
                    <b>🔥 JETZT (18:30 – 20:00):</b> Klangkollektiv Live @ <b>Bühne</b>
                </div>
                <div style="padding-top:8px;">
                    <b>⏭️ ALS NÄCHSTES (20:30 – 22:00):</b> Nachtlicht Echo @ <b>Bühne</b><br>
                    <span style="font-size:0.82rem; color:#111111; background:#F9DF74; padding:2px 8px; border-radius:999px; border:1.5px solid #111111; font-weight:700; display:inline-block; margin-top:4px;">
                        💡 Tipp: Spätestens 20:05 Uhr losgehen (~4 Min. Fußweg von Foodtrucks).
                    </span>
                </div>
                {saved_summary_html}
            </div>
            """,
            unsafe_allow_html=True,
        )

        btn_label = (
            "📅 GANZEN PLAN SCHLIESSEN ▲"
            if st.session_state.show_full_schedule
            else "📅 GANZEN PLAN ANZEIGEN ▼"
        )
        if st.button(btn_label, use_container_width=True):
            st.session_state.show_full_schedule = not st.session_state.show_full_schedule
            st.rerun()

        if st.session_state.show_full_schedule:
            st.markdown("#### 🗓️ Festival-Timeplan (Stand: 18:30 Uhr)")

            if len(st.session_state.schedule_items) < len(DEFAULT_SCHEDULE):
                if st.button("🔄 Standard-Acts wiederherstellen", use_container_width=True, key="btn_restore_acts"):
                    existing_ids = {x["id"] for x in st.session_state.schedule_items}
                    for d_item in DEFAULT_SCHEDULE:
                        if d_item["id"] not in existing_ids:
                            st.session_state.schedule_items.append(dict(d_item))
                    st.rerun()

            for item in list(st.session_state.schedule_items):
                act_id = item["id"]
                is_done = item.get("status") == "done"
                is_live = item.get("status") == "live"
                is_saved = (act_id in st.session_state.saved_act_ids) and (not is_done)

                if is_done:
                    status_badge = (
                        '<span style="background:#D8D2C5;color:#444444;border:1.5px solid #111111;border-radius:999px;padding:2px 8px;font-size:0.74rem;font-weight:700;margin-left:6px;">VORBEI</span>'
                    )
                    card_bg = "#EFEAE0"
                    title_style = "font-size:1.05rem;font-weight:700;margin-top:6px;text-decoration:line-through;color:#555555;"
                    note_html = f'<div style="font-size:0.84rem;color:#555555;">{esc(item["note"])}</div>'
                elif is_live:
                    status_badge = (
                        '<span style="background:#F8BBD8;color:#111111;border:1.5px solid #111111;border-radius:999px;padding:2px 8px;font-size:0.74rem;font-weight:700;margin-left:6px;">🔥 LÄUFT JETZT</span>'
                    )
                    card_bg = "#FFFDF7"
                    title_style = "font-size:1.05rem;font-weight:700;margin-top:6px;color:#111111;"
                    note_html = f'<div style="font-size:0.84rem;color:#111111;">{esc(item["note"])}</div>'
                else:
                    status_badge = (
                        '<span style="background:#F8BBD8;color:#111111;border:1.5px solid #111111;border-radius:999px;padding:2px 8px;font-size:0.74rem;font-weight:700;margin-left:6px;">🔔 NOTIFY AN</span>'
                        if is_saved
                        else ""
                    )
                    card_bg = "#FFFDF7"
                    title_style = "font-size:1.05rem;font-weight:700;margin-top:6px;color:#111111;"
                    note_html = f'<div style="font-size:0.84rem;color:#111111;">{esc(item["note"])}</div>'

                card_html = (
                    f'<div class="schedule-card-top" style="background:{card_bg};">'
                    f'<div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px;">'
                    f'<div><span class="sticker-yellow" style="margin:0;">⏰ {esc(item["time"])}</span>{status_badge}</div>'
                    f'<span style="font-size:0.8rem;font-weight:700;color:#111111;background:#95AC6A;padding:2px 8px;border-radius:999px;border:1.5px solid #111111;">{esc(item["stage"])}</span>'
                    f'</div>'
                    f'<div style="{title_style}">{esc(item["act"])}</div>'
                    f'{note_html}'
                    f'</div>'
                )
                st.markdown(card_html, unsafe_allow_html=True)

                if is_done:
                    _, _empty_col, del_col = st.columns([2.2, 1, 1])
                    with del_col:
                        if st.button("🗑️ Löschen", key=f"btn_del_done_{act_id}", use_container_width=False):
                            st.session_state.schedule_items = [
                                x for x in st.session_state.schedule_items if x["id"] != act_id
                            ]
                            if act_id in st.session_state.saved_act_ids:
                                st.session_state.saved_act_ids.remove(act_id)
                            st.rerun()
                else:
                    _, act_c1, act_c2 = st.columns([2.2, 1, 1])
                    with act_c1:
                        notify_btn_label = "Notify !" if is_saved else "Notify"
                        if st.button(
                            notify_btn_label,
                            key=f"btn_notify_{act_id}",
                            type="primary" if is_saved else "secondary",
                        ):
                            if is_saved:
                                st.session_state.saved_act_ids.remove(act_id)
                            else:
                                st.session_state.saved_act_ids.append(act_id)
                            st.rerun()
                    with act_c2:
                        if st.button("🗑️ Löschen", key=f"btn_del_{act_id}"):
                            st.session_state.schedule_items = [
                                x for x in st.session_state.schedule_items if x["id"] != act_id
                            ]
                            if act_id in st.session_state.saved_act_ids:
                                st.session_state.saved_act_ids.remove(act_id)
                            st.rerun()

        st.markdown(
            f"""
            <div class="brutal-card-pink" style="margin-top:10px;">
                <span class="sticker-berry">🛸 {esc(st.session_state.crew_label.upper())} ({len(st.session_state.friends)} ONLINE)</span>
                <p style="font-size:0.88rem; margin:6px 0 0 0;">
                    🛸 <b>Lina</b> @ <i>Foodtrucks</i> • <b>Tom</b> @ <i>Bühne</i> • <b>Sara</b> @ <i>Wasser</i>.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ------------------------------------------
    # VIEW 2: INTERACTIVE MAP & DISTANCES
    # ------------------------------------------
    elif st.session_state.active_page == "🗺️ Map":
        all_categories = list(CATEGORY_COLORS.keys())
        selected_categories = st.multiselect(
            "Filter auf der Karte:",
            options=all_categories,
            default=all_categories,
        )
        filtered_spots = [s for s in SPOTS if s["category"] in selected_categories]

        spot_names = [s["name"] for s in SPOTS]
        c1, c2 = st.columns(2)
        with c1:
            start_spot_name = st.selectbox("Von:", spot_names, index=0)
        with c2:
            end_spot_name = st.selectbox("Nach:", spot_names, index=1)

        start_spot = next(s for s in SPOTS if s["name"] == start_spot_name)
        end_spot = next(s for s in SPOTS if s["name"] == end_spot_name)

        if start_spot_name != end_spot_name:
            meters, minutes = calculate_distance(start_spot, end_spot)
            st.markdown(
                f"""
                <div class="brutal-card-sage" style="text-align:center; font-size:0.98rem;">
                    📏 <b>ca. {meters} Meter</b> &nbsp;•&nbsp; ⏱️ <b>~{minutes} Min. zu Fuß</b>
                </div>
                """,
                unsafe_allow_html=True,
            )

        render_exact_eventkarte(st.session_state.friends, highlight_spot_name=end_spot_name)

        st.markdown("### 🎪 Alle Spots & Angebote")
        for spot in filtered_spots:
            badge_text_color = "#111111"
            st.markdown(
                f"""
                <div class="brutal-card">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <span style="font-size:1.1rem; font-weight:700;">{esc(spot['name'])}</span>
                        <span style="background:{spot['badge_bg']}; color:{badge_text_color}; border:2px solid #111111; border-radius:999px; padding:2px 10px; font-size:0.75rem; font-weight:700;">
                            {esc(spot['status'])}
                        </span>
                    </div>
                    <div style="font-size:0.82rem; font-weight:700; color:#111111; background:#F9F4E8; padding:2px 8px; border-radius:999px; border:1.5px solid #111111; display:inline-block; margin-top:4px;">
                        {esc(spot['category'])} • {spot['walk_min']} Min. (~{spot['meters']}m)
                    </div>
                    <p style="margin:8px 0 0 0; font-size:0.88rem; color:#111111;">
                        {esc(spot['info'])}
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # ------------------------------------------
    # VIEW 3: CREW RADAR & MEETUP CALL
    # ------------------------------------------
    elif st.session_state.active_page == "🛸 Crew":
        st.markdown(
            f"""
            <div class="brutal-card-yellow">
                <span class="sticker-pink">CREW RADAR</span>
                <h3 style="margin:6px 0 4px 0; color:#111111;">🛸 {esc(st.session_state.crew_label)}</h3>
                <p style="margin:0; font-size:0.88rem; color:#111111;">
                    Verknüpfe Freund:innen per <b>Ticket-Code</b> und sende einen Sammelruf zum Treffpunkt.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        with st.expander("✏️ Crew-Name anpassen"):
            updated_crew_name = st.text_input(
                "Name deiner Crew",
                value=st.session_state.crew_label,
                placeholder="z. B. Meine Crew",
            )
            if st.button("Crew-Name speichern", key="btn_save_crew_name"):
                st.session_state.crew_label = updated_crew_name.strip() if updated_crew_name.strip() else "Meine Crew"
                st.rerun()

        meetup_spot = st.selectbox(
            "Treffpunkt auswählen:",
            ["Du bist hier (Zentrum)", "Wasser (2 Min.)", "Foodtrucks (4 Min.)", "Awareness-Team (3 Min.)"],
        )
        if st.button("🚨 CREW ZUM TREFFPUNKT RUFEN!", use_container_width=True):
            st.session_state.meetup_alert = (
                f"{st.session_state.user_name} hat die Crew zum {meetup_spot} gerufen!"
            )
            st.rerun()

        if st.session_state.meetup_alert:
            if st.button("✅ Sammelruf beenden", use_container_width=True):
                st.session_state.meetup_alert = None
                st.rerun()

        st.markdown("#### 📍 Aktuelle Standorte deiner Crew")
        for f in st.session_state.friends:
            code_badge = f" • Code: {esc(f['ticket_code'])}" if f.get("ticket_code") else ""
            st.markdown(
                f"""
                <div class="brutal-card">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <span style="font-size:1.05rem; font-weight:700;">🛸 {esc(f['name'])}<span style="font-size:0.78rem; color:#111111; background:#F9DF74; padding:1px 7px; border-radius:999px; border:1.5px solid #111111; margin-left:6px;">{code_badge.lstrip(" • ")}</span></span>
                        <span class="sticker-sage" style="margin:0;">{esc(f['last_seen'])}</span>
                    </div>
                    <div style="font-size:0.85rem; font-weight:700; color:#111111; background:#F8BBD8; padding:2px 8px; border-radius:999px; border:1.5px solid #111111; display:inline-block; margin-top:6px;">
                        📍 {esc(f['spot'])}
                    </div>
                    <div style="font-size:0.85rem; color:#111111; margin-top:6px;">
                        {esc(f['status'])}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("#### ➕ Freund:in per Ticket-Code hinzufügen")
        with st.form("add_friend_form", clear_on_submit=True):
            new_friend_code = st.text_input(
                "Ticket-Code und Name der Person",
                placeholder="z. B. EM-2041 oder EM-3319",
            )
            new_friend_spot = st.selectbox("Treffpunkt-Zone", [s["name"] for s in SPOTS])
            submitted = st.form_submit_button("Per Ticket-Code verknüpfen ➕")
            if submitted and new_friend_code.strip():
                clean_code = new_friend_code.strip().upper()
                already_added = any(item.get("ticket_code") == clean_code for item in st.session_state.friends)
                if not already_added:
                    if clean_code in KNOWN_DEMO_TICKETS:
                        demo_name, demo_spot, demo_status = KNOWN_DEMO_TICKETS[clean_code]
                        spot_obj = next(s for s in SPOTS if s["name"] == demo_spot)
                        ox, oy = spot_obj["friend_offset"]
                        st.session_state.friends.append(
                            {
                                "name": demo_name,
                                "ticket_code": clean_code,
                                "spot": demo_spot,
                                "last_seen": "Gerade verknüpft",
                                "status": demo_status,
                                "x": spot_obj["x"] + ox,
                                "y": spot_obj["y"] + oy,
                            }
                        )
                    else:
                        spot_obj = next(s for s in SPOTS if s["name"] == new_friend_spot)
                        ox, oy = spot_obj["friend_offset"]
                        st.session_state.friends.append(
                            {
                                "name": f"Gast ({clean_code})",
                                "ticket_code": clean_code,
                                "spot": new_friend_spot,
                                "last_seen": "Gerade verknüpft",
                                "status": "Per Ticket-Code im Radar verknüpft 🎉",
                                "x": spot_obj["x"] + ox,
                                "y": spot_obj["y"] + oy,
                            }
                        )
                st.rerun()

    # ------------------------------------------
    # VIEW 4: LOST & FOUND (MESSAGE + PHOTO + OWN POSTS)
    # ------------------------------------------
    elif st.session_state.active_page == "🔎 Found":
        st.markdown(
            """
            <div class="brutal-card-yellow">
                <span class="sticker-sage">COMMUNITY BOARD</span>
                <h3 style="margin:6px 0 4px 0; color:#111111;">🔎 Lost &amp; Found</h3>
                <p style="margin:0; font-size:0.88rem; color:#111111;">
                    Poste Fund- oder Suchmeldungen und verwalte deine eigenen Beiträge.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        with st.form("lost_found_form", clear_on_submit=True):
            lf_type = st.radio("Meldungstyp:", ["GEFUNDEN", "GESUCHT"], horizontal=True)
            lf_title = st.text_input("Was wurde gefunden / verloren?", placeholder="z. B. Schwarze Stofftasche mit Schlüssel")
            lf_location = st.text_input("Ort / Abgabeort", placeholder="z. B. Nähe Wasser oder Awareness-Team")
            lf_photo = st.file_uploader("Foto hochladen (optional)", type=["png", "jpg", "jpeg"])
            lf_submit = st.form_submit_button("Meldung posten 📢")

            if lf_submit and lf_title.strip():
                encoded_img = None
                if lf_photo is not None:
                    encoded_img = base64.b64encode(lf_photo.getvalue()).decode("utf-8")
                st.session_state.lost_found_items.insert(
                    0,
                    {
                        "id": f"post-{uuid.uuid4().hex[:10]}",
                        "type": lf_type,
                        "title": lf_title.strip(),
                        "location": lf_location.strip() if lf_location.strip() else "Eventgelände",
                        "author": st.session_state.user_name,
                        "time": "Gerade eben",
                        "img_b64": encoded_img,
                        "found_update": "",
                    },
                )
                st.rerun()

        st.markdown("#### 📋 Aktuelle Meldungen")

        # --- FILTER: Typ, Gegenstand, Ort, Freitext ---
        with st.expander("🔍 Meldungen filtern", expanded=True):
            filter_types = st.multiselect(
                "Meldungstyp",
                ["GEFUNDEN", "GESUCHT"],
                default=["GEFUNDEN", "GESUCHT"],
                key="lf_filter_types",
            )
            fc1, fc2 = st.columns(2)
            with fc1:
                filter_item = st.selectbox(
                    "Gegenstand",
                    ["Alle Gegenstände"] + list(LF_ITEM_CATEGORIES.keys()) + ["Sonstiges"],
                    key="lf_filter_item",
                )
            with fc2:
                filter_place = st.selectbox(
                    "Ort",
                    ["Alle Orte"] + [s["name"] for s in SPOTS],
                    key="lf_filter_place",
                )
            filter_text = st.text_input(
                "Freitext-Suche",
                placeholder="z. B. schwarz, Etui, USB-C …",
                key="lf_filter_text",
            )

        def lf_item_category(entry):
            title = entry["title"].lower()
            for cat, keywords in LF_ITEM_CATEGORIES.items():
                if any(k in title for k in keywords):
                    return cat
            return "Sonstiges"

        def lf_matches(entry):
            if entry["type"] not in filter_types:
                return False
            if filter_item != "Alle Gegenstände" and lf_item_category(entry) != filter_item:
                return False
            place_text = f"{entry.get('location', '')} {entry.get('found_update', '')}".lower()
            if filter_place != "Alle Orte":
                tokens = [t.strip().lower() for t in filter_place.split("/")]
                if not any(t and t in place_text for t in tokens):
                    return False
            if filter_text.strip():
                haystack = f"{entry['title']} {place_text} {entry.get('author', '')}".lower()
                if filter_text.strip().lower() not in haystack:
                    return False
            return True

        filtered_lf_items = [e for e in st.session_state.lost_found_items if lf_matches(e)]
        st.caption(f"{len(filtered_lf_items)} von {len(st.session_state.lost_found_items)} Meldungen")

        def is_own_post(entry):
            return entry.get("author") == st.session_state.user_name and not str(entry.get("id", "")).startswith("demo-")

        def render_lf_entry(entry, is_own):
            badge_class = "sticker-sage" if entry["type"] == "GEFUNDEN" else "sticker-berry"
            img_html = ""
            if entry.get("img_b64"):
                img_html = f'<img src="data:image/png;base64,{entry["img_b64"]}" style="width:100%; max-height:220px; object-fit:cover; border-radius:14px; border:2px solid #111111; margin-top:8px;" />'
            update_html = ""
            if entry.get("found_update"):
                update_html = f'<div style="margin-top:8px;margin-bottom:8px;padding:8px 10px;background:#DDE8CC;border:1.5px solid #111;border-radius:12px;font-size:0.84rem;"><b>Update:</b> {esc(entry["found_update"])}</div>'
            own_tag = (
                '<span class="sticker-pink" style="margin-left:6px;">✨ DEIN BEITRAG</span>' if is_own else ""
            )

            card_key = f"lfcard_own_{entry['id']}" if is_own else f"lfcard_{entry['id']}"
            with st.container(key=card_key):
                st.markdown(
                    f"""
                    <div class="lf-card-body">
                        <div class="lf-meta-row">
                            <div class="lf-badges-left">
                                <span class="{badge_class}" style="margin:0;">{esc(entry['type'])}</span>{own_tag}
                            </div>
                            <span class="lf-time-author">{esc(entry['time'])} • {esc(entry['author'])}</span>
                        </div>
                        <div style="font-size:1.05rem; font-weight:700; margin-top:8px;">{esc(entry['title'])}</div>
                        <div style="font-size:0.84rem; color:#111111; background:#F8BBD8; padding:2px 8px; border-radius:999px; border:1.5px solid #111111; display:inline-block; font-weight:700; margin-top:6px; margin-bottom:8px;">📍 {esc(entry['location'])}</div>
                        {update_html}
                        {img_html}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                # --- "Gefunden"-Button klein & rechtsbündig innerhalb der Karte ---
                if entry["type"] == "GESUCHT" and not is_own:
                    found_id = entry["id"]
                    form_open = st.session_state.lf_found_open == found_id
                    if st.button(
                        "✖ Abbrechen" if form_open else "✅ Gefunden",
                        key=f"btn_found_{found_id}",
                        type="primary" if form_open else "secondary",
                    ):
                        st.session_state.lf_found_open = None if form_open else found_id
                        st.rerun()

                    if form_open:
                        with st.form(f"found_form_{found_id}", clear_on_submit=True):
                            found_where = st.text_input(
                                "Wo hast du es gefunden?",
                                placeholder="z. B. Neben dem Wasserstand, abgegeben beim Awareness-Team",
                                key=f"found_where_{found_id}",
                            )
                            found_submit = st.form_submit_button("Fundort hinzufügen 📍")
                            if found_submit and found_where.strip():
                                for stored in st.session_state.lost_found_items:
                                    if stored.get("id") == found_id:
                                        stored["found_update"] = (
                                            f"Gefunden von {st.session_state.user_name}: {found_where.strip()}"
                                        )
                                        stored["time"] = "Gerade gefunden"
                                st.session_state.lf_found_open = None
                                st.rerun()

                # --- Eigene Beiträge verwalten ---
                if is_own:
                    post_id = entry["id"]
                    with st.expander("✏️ Beitrag verwalten", expanded=False):
                        with st.form(f"edit_lf_{post_id}"):
                            edit_type = st.radio(
                                "Meldungstyp ändern",
                                ["GEFUNDEN", "GESUCHT"],
                                index=0 if entry["type"] == "GEFUNDEN" else 1,
                                horizontal=True,
                                key=f"edit_type_{post_id}",
                            )
                            edit_title = st.text_input("Beschreibung", value=entry["title"], key=f"edit_title_{post_id}")
                            edit_location = st.text_input("Ort / Abgabeort", value=entry["location"], key=f"edit_location_{post_id}")
                            edit_update = st.text_input(
                                "Update (z. B. abgegeben bei Awareness / Gegenstand wieder abgeholt)",
                                value=entry.get("found_update", ""),
                                key=f"edit_update_{post_id}",
                            )
                            save_edit = st.form_submit_button("Änderungen speichern")
                            if save_edit and edit_title.strip():
                                for stored in st.session_state.lost_found_items:
                                    if stored.get("id") == post_id:
                                        stored["type"] = edit_type
                                        stored["title"] = edit_title.strip()
                                        stored["location"] = edit_location.strip() or "Eventgelände"
                                        stored["found_update"] = edit_update.strip()
                                        stored["time"] = "Aktualisiert"
                                st.rerun()

                        _, del_own_col = st.columns([3, 1.4])
                        with del_own_col:
                            if st.button("🗑️ Löschen", key=f"delete_lf_{post_id}", use_container_width=True):
                                st.session_state.lost_found_items = [
                                    item for item in st.session_state.lost_found_items
                                    if item.get("id") != post_id
                                ]
                                st.rerun()

        own_items = [e for e in filtered_lf_items if is_own_post(e)]
        other_items = [e for e in filtered_lf_items if not is_own_post(e)]

        st.markdown(f"##### 👤 Meine Beiträge ({len(own_items)})")
        if own_items:
            for entry in own_items:
                render_lf_entry(entry, is_own=True)
        else:
            st.caption("Du hast noch keine Meldung gepostet – oder keine passt zum Filter.")

        st.markdown(f"##### 👥 Beiträge von anderen ({len(other_items)})")
        if other_items:
            for entry in other_items:
                render_lf_entry(entry, is_own=False)
        else:
            st.caption("Keine Meldungen von anderen passend zu deinem Filter.")

    # ------------------------------------------
    # VIEW 5: SETTINGS (NOTIFICATIONS, PRIVACY, LOGOUT)
    # ------------------------------------------
    elif st.session_state.active_page == "⚙️ Settings":
        st.markdown(
            f"""
            <div class="brutal-card-pink">
                <span class="sticker-yellow">{esc(t("settings_sticker"))}</span>
                <h3 style="margin:6px 0 4px 0; color:#111111;">⚙️ {esc(t("settings_title"))}</h3>
                <p style="margin:0; font-size:0.88rem; color:#111111;">
                    {esc(t("settings_intro"))}
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(f"#### 🔔 {t('notif_heading')}")
        with st.container(key="lang_box"):
            lang_options = list(LANGUAGES.keys())
            chosen_lang = st.selectbox(
                "🌐 " + t("language_label"),
                lang_options,
                index=lang_options.index(st.session_state.language),
                format_func=lambda code: LANGUAGES[code],
                key="select_language",
            )
            if chosen_lang != st.session_state.language:
                st.session_state.language = chosen_lang
                st.rerun()

        st.session_state.notif_crew_calls = st.toggle(
            t("toggle_crew"),
            value=st.session_state.notif_crew_calls,
            key="toggle_notif_crew",
        )
        st.session_state.notif_live_news = st.toggle(
            t("toggle_news"),
            value=st.session_state.notif_live_news,
            key="toggle_notif_news",
        )
        st.session_state.notif_timetable = st.toggle(
            t("toggle_timetable"),
            value=st.session_state.notif_timetable,
            key="toggle_notif_timetable",
        )

        st.markdown(f"#### 👤 {t('profile_heading')}")
        st.markdown(
            f"""
            <div class="brutal-card">
                <div><b>{esc(t("name"))}:</b> {esc(st.session_state.user_name)}</div>
                <div style="margin-top:4px;"><b>{esc(t("ticket_code"))}:</b> {esc(st.session_state.ticket_id)}</div>
                <div style="margin-top:4px;"><b>Festival:</b> {esc(st.session_state.festival_name)}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.session_state.share_crew_location = st.toggle(
            t("toggle_share_loc"),
            value=st.session_state.share_crew_location,
            key="toggle_share_loc",
        )

        if st.button(t("back_home"), use_container_width=True, key="btn_settings_back_home"):
            st.session_state.active_page = "🏠 Home"
            st.rerun()

        st.markdown(f"#### 🚪 {t('account_heading')}")
        if st.button(t("logout"), use_container_width=True, key="btn_settings_logout"):
            st.session_state.logged_in = False
            st.session_state.active_page = "🏠 Home"
            st.rerun()

# ==========================================
# END-OF-APP PROTOTYPE FOOTER & LEGAL SECTIONS
# ==========================================
render_legal_footer()
