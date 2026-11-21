import base64
import json
import math
import streamlit as st
import streamlit.components.v1 as components

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="EVENTMATE // KLANGFELD '26",
    page_icon="⚡",
    layout="centered",
)

# --- SOFT EDITORIAL APP PALETTE CSS (#F9F4E8, #F9DF74, #F8BBD8, #95AC6A, #B6C7E8, #111111) ---
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Anton&family=Space+Grotesk:wght@400;600;700&display=swap');

.stApp {
    background-color: #F9F4E8;
    font-family: 'Space Grotesk', sans-serif;
    color: #111111;
}

header[data-testid="stHeader"], footer {
    visibility: hidden;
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
    transform: rotate(-2deg);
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
    box-shadow: 2px 2px 0px #111111;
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
    box-shadow: 2px 2px 0px #111111;
}

.sticker-berry {
    display: inline-block;
    background-color: #9A2F6B;
    color: #F9F4E8;
    font-weight: 700;
    font-size: 0.78rem;
    padding: 3px 10px;
    border: 2px solid #111111;
    border-radius: 999px;
    box-shadow: 2px 2px 0px #111111;
}

.brutal-card {
    background-color: #FFFDF7;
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

div.stButton > button {
    background-color: #111111 !important;
    color: #F9F4E8 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 700 !important;
    border: 2px solid #111111 !important;
    border-radius: 999px !important;
    padding: 0.48rem 1rem !important;
    box-shadow: 2.5px 2.5px 0px #F8BBD8 !important;
    transition: all 0.15s ease;
}
div.stButton > button:hover {
    background-color: #F9DF74 !important;
    color: #111111 !important;
    transform: translate(-1px, -1px);
    box-shadow: 3.5px 3.5px 0px #111111 !important;
}

div[data-baseweb="input"] > div {
    border: 2px solid #111111 !important;
    border-radius: 14px !important;
    background-color: #FFFDF7 !important;
}
</style>
""",
    unsafe_allow_html=True,
)

# --- SESSION STATE INITIALIZATION ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_name" not in st.session_state:
    st.session_state.user_name = "Maya"
if "ticket_id" not in st.session_state:
    st.session_state.ticket_id = ""
if "active_page" not in st.session_state:
    st.session_state.active_page = "🏠 Home"
if "show_full_schedule" not in st.session_state:
    st.session_state.show_full_schedule = False
if "friends" not in st.session_state:
    st.session_state.friends = [
        {
            "name": "Lina",
            "spot": "FOOD COURT SÜD",
            "last_seen": "Gerade eben",
            "status": "Holt vegane Bowls 🥗",
            "x": 158,
            "y": 225,
        },
        {
            "name": "Tom",
            "spot": "MAIN STAGE",
            "last_seen": "Vor 4 Min.",
            "status": "Links vorne bei der Bühne 🎤",
            "x": 275,
            "y": 92,
        },
        {
            "name": "Sara",
            "spot": "WATER BAR",
            "last_seen": "Vor 1 Min.",
            "status": "Füllt Flasche auf 💧",
            "x": 318,
            "y": 240,
        },
    ]
if "meetup_alert" not in st.session_state:
    st.session_state.meetup_alert = None
if "lost_found_items" not in st.session_state:
    st.session_state.lost_found_items = [
        {
            "type": "GEFUNDEN",
            "title": "Schwarze Powerbank mit USB-C Kabel",
            "location": "Abgegeben bei: Awareness & Care",
            "author": "Lina",
            "time": "Vor 18 Min.",
            "img_b64": None,
        },
        {
            "type": "GESUCHT",
            "title": "Silberne Sonnenbrille im Etui",
            "location": "Zuletzt gesehen: Nähe Food Court Süd",
            "author": "Tom",
            "time": "Vor 35 Min.",
            "img_b64": None,
        },
    ]

# --- FULL FESTIVAL SCHEDULE ---
EVENT_SCHEDULE = [
    {"time": "13:30", "stage": "Gate Süd", "act": "Einlass & Bändchen-Check", "note": "Schnellster Eingang vor 14:30"},
    {"time": "14:30", "stage": "Main Stage", "act": "Klangfeld Warm-Up DJ Set", "note": "Sonnencreme & Water Bar offen"},
    {"time": "16:15", "stage": "Main Stage", "act": "Mila & The Waves", "note": "Indie / Synth-Pop"},
    {"time": "18:30", "stage": "Main Stage", "act": "Nina Chuba (LIVE JETZT 🔥)", "note": "Hauptbühne – voll"},
    {"time": "20:30", "stage": "Main Stage", "act": "Fred again.. (ALS NÄCHSTES ⏭️)", "note": "Jacke mitnehmen – wird frischer"},
    {"time": "22:15", "stage": "Main Stage", "act": "Closing Set & Lichtshow", "note": "Shuttlebusse fahren bis 01:00 Uhr"},
]

# --- FESTIVAL SPOTS ---
SPOTS = [
    {
        "name": "MAIN STAGE",
        "short": "MAIN STAGE",
        "subtitle": "Hauptbühne • Headliner",
        "category": "Bühne",
        "icon": "🎤",
        "x": 300,
        "y": 78,
        "info": "Headliner & Live-Acts (14:00 – 23:30 Uhr). Front-of-Stage Zugang links.",
        "status": "LIVE JETZT",
        "tag_color": "#F8BBD8",
    },
    {
        "name": "FOOD COURT SÜD",
        "short": "FOOD COURT",
        "subtitle": "Burger, Vegan & Bowls",
        "category": "Essen & Trinken",
        "icon": "🍔",
        "x": 145,
        "y": 215,
        "info": "Vegane Bowls (9,50 €), Smash Burger (11,00 €), Loaded Fries (5,50 €).",
        "status": "~5 MIN. WARTEZEIT",
        "tag_color": "#F9DF74",
    },
    {
        "name": "STREETFOOD ALLEY",
        "short": "STREETFOOD",
        "subtitle": "Pizza, Falafel & Crêpes",
        "category": "Essen & Trinken",
        "icon": "🍕",
        "x": 455,
        "y": 205,
        "info": "Steinofenpizza (10,00 €), Falafel-Wrap (8,50 €), Matcha & Crêpes (5,00 €).",
        "status": "~10 MIN. WARTEZEIT",
        "tag_color": "#F9DF74",
    },
    {
        "name": "WC NORD",
        "short": "WC NORD",
        "subtitle": "Sanitärzone & Waschbecken",
        "category": "Toiletten",
        "icon": "🚻",
        "x": 105,
        "y": 95,
        "info": "Barrierefreie Kabinen, Spiegel & Handwaschstationen.",
        "status": "FREI (~3 MIN.)",
        "tag_color": "#95AC6A",
    },
    {
        "name": "WC OST",
        "short": "WC OST",
        "subtitle": "Große Sanitärzone",
        "category": "Toiletten",
        "icon": "🚻",
        "x": 500,
        "y": 325,
        "info": "Direkt neben dem Ost-Zugang.",
        "status": "VOLL (~12 MIN.)",
        "tag_color": "#9A2F6B",
    },
    {
        "name": "WATER BAR",
        "short": "WATER BAR",
        "subtitle": "Gratis Trinkwasser",
        "category": "Wasser",
        "icon": "💧",
        "x": 300,
        "y": 230,
        "info": "Kostenloses Trinkwasser zum Auffüllen faltbarer Flaschen (bis 0,5l).",
        "status": "GRATIS • 0 MIN.",
        "tag_color": "#B6C7E8",
    },
    {
        "name": "AWARENESS & CARE",
        "short": "AWARENESS",
        "subtitle": "Safe Space & Erste Hilfe",
        "category": "Sicherheit & Hilfe",
        "icon": "💜",
        "x": 165,
        "y": 355,
        "info": "Geschultes Awareness-Team, Ruhezone, kostenlose Ohrstöpsel & Sanitäter.",
        "status": "24/7 SAFE SPACE",
        "tag_color": "#F8BBD8",
    },
    {
        "name": "GATE SÜD / EXIT",
        "short": "GATE SÜD",
        "subtitle": "Haupteingang & Notausgang",
        "category": "Ein-/Ausgang",
        "icon": "🚪",
        "x": 300,
        "y": 415,
        "info": "Zugang zum Shuttlebus (alle 10 Min.) & Haupt-Notausgang.",
        "status": "GEÖFFNET",
        "tag_color": "#95AC6A",
    },
    {
        "name": "MEETING POINT",
        "short": "MEETING POINT",
        "subtitle": "Treffpunkt 'Pink Tower'",
        "category": "Treffpunkt",
        "icon": "📍",
        "x": 405,
        "y": 115,
        "info": "Gut sichtbarer Treffpunkt für eure Crew – funktioniert auch offline!",
        "status": "OFFLINE-SPOT",
        "tag_color": "#F9DF74",
    },
]

CATEGORY_COLORS = {
    "Bühne": "#F8BBD8",
    "Essen & Trinken": "#F9DF74",
    "Toiletten": "#95AC6A",
    "Wasser": "#B6C7E8",
    "Sicherheit & Hilfe": "#F8BBD8",
    "Ein-/Ausgang": "#95AC6A",
    "Treffpunkt": "#F9DF74",
}


def calculate_distance(spot1, spot2):
    dx = (spot1["x"] - spot2["x"]) * 0.5
    dy = (spot1["y"] - spot2["y"]) * 0.5
    meters = int(math.sqrt(dx**2 + dy**2))
    minutes = max(1, round(meters / 75))
    return meters, minutes


def render_interactive_map(spots_to_show, friends_list, route_start=None, route_end=None):
    spots_json = json.dumps(spots_to_show)
    friends_json = json.dumps(friends_list)
    cat_colors_json = json.dumps(CATEGORY_COLORS)

    route_svg = ""
    if route_start and route_end and route_start["name"] != route_end["name"]:
        route_svg = f"""
        <line x1="{route_start['x']}" y1="{route_start['y']}" x2="{route_end['x']}" y2="{route_end['y']}"
              stroke="#9A2F6B" stroke-width="5" stroke-dasharray="10,7" stroke-linecap="round" />
        <circle cx="{route_start['x']}" cy="{route_start['y']}" r="24" fill="none" stroke="#111111" stroke-width="3" />
        <circle cx="{route_end['x']}" cy="{route_end['y']}" r="24" fill="none" stroke="#9A2F6B" stroke-width="3" />
        """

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
      .map-wrapper {{
        position: relative;
        border: 2.5px solid #111111;
        border-radius: 24px;
        overflow: hidden;
        box-shadow: 5px 5px 0px #111111;
        background: #F8BBD8;
        height: 450px;
        cursor: grab;
      }}
      .map-wrapper:active {{
        cursor: grabbing;
      }}
      svg {{
        width: 100%;
        height: 100%;
        display: block;
      }}
      .zoom-controls {{
        position: absolute;
        top: 12px;
        right: 12px;
        display: flex;
        flex-direction: column;
        gap: 6px;
        z-index: 10;
      }}
      .zoom-btn {{
        width: 36px;
        height: 36px;
        border-radius: 12px;
        border: 2px solid #111111;
        background: #F9F4E8;
        color: #111111;
        font-weight: 700;
        font-size: 18px;
        cursor: pointer;
        box-shadow: 2px 2px 0px #111111;
        display: flex;
        align-items: center;
        justify-content: center;
      }}
      .zoom-btn:hover {{
        background: #F9DF74;
      }}
      .hint-pill {{
        position: absolute;
        top: 12px;
        left: 12px;
        background: #F9F4E8;
        color: #111111;
        border: 2px solid #111111;
        border-radius: 999px;
        padding: 4px 10px;
        font-size: 11px;
        font-weight: 700;
        box-shadow: 2px 2px 0px #111111;
        z-index: 10;
      }}
      .popup-card {{
        position: absolute;
        bottom: 12px;
        left: 12px;
        right: 12px;
        background: #FFFDF7;
        color: #111111;
        border: 2px solid #111111;
        border-radius: 18px;
        padding: 12px 14px;
        box-shadow: 4px 4px 0px #111111;
        display: none;
        z-index: 20;
      }}
      .popup-header {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-weight: 700;
        font-size: 15px;
      }}
      .close-btn {{
        background: #F9DF74;
        color: #111111;
        border: 2px solid #111111;
        border-radius: 999px;
        padding: 1px 8px;
        font-size: 12px;
        font-weight: 700;
        cursor: pointer;
      }}
      .spot-group {{
        cursor: pointer;
      }}
    </style>
    </head>
    <body>
      <div class="map-wrapper" id="mapWrapper">
        <div class="hint-pill">🖱️ Ziehen, Zoomen & Pins antippen</div>
        <div class="zoom-controls">
          <button class="zoom-btn" onclick="zoomMap(0.25)" title="Reinzoomen">+</button>
          <button class="zoom-btn" onclick="zoomMap(-0.25)" title="Rauszoomen">−</button>
          <button class="zoom-btn" onclick="resetMap()" title="Zurücksetzen" style="font-size:13px;">⟲</button>
        </div>

        <svg id="festivalSvg" viewBox="0 0 600 460" xmlns="http://www.w3.org/2000/svg">
          <g id="viewport">
            <!-- Soft pink outer background -->
            <rect x="-150" y="-150" width="900" height="760" fill="#F8BBD8" />

            <!-- Sage green festival meadow island -->
            <path d="M 38,55 Q 300,18 562,52 L 552,395 Q 300,442 46,398 Z"
                  fill="#95AC6A" stroke="#111111" stroke-width="2.5" />

            <!-- Sunny yellow meadow patches -->
            <ellipse cx="145" cy="155" rx="75" ry="42" fill="#F9DF74" opacity="0.65" />
            <ellipse cx="455" cy="260" rx="80" ry="50" fill="#F9DF74" opacity="0.65" />

            <!-- Periwinkle blue festival pond -->
            <path d="M 375,275 Q 415,255 442,282 Q 450,312 412,318 Q 372,315 375,275 Z"
                  fill="#B6C7E8" stroke="#111111" stroke-width="2" />

            <!-- Cream Walking Paths -->
            <path d="M 300,415 L 300,230 L 300,78" fill="none" stroke="#F9F4E8" stroke-width="15" stroke-linecap="round" />
            <path d="M 300,415 L 300,230 L 300,78" fill="none" stroke="#111111" stroke-width="2" stroke-dasharray="6,6" />
            <path d="M 105,95 L 145,215 L 300,230 L 455,205 L 500,325" fill="none" stroke="#F9F4E8" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" />
            <path d="M 165,355 L 300,230 L 405,115" fill="none" stroke="#F9F4E8" stroke-width="10" stroke-linecap="round" />

            <!-- Decorative Trees -->
            <g transform="translate(72, 275)">
              <circle cx="0" cy="-6" r="11" fill="#F9DF74" stroke="#111111" stroke-width="2" />
              <rect x="-2" y="4" width="4" height="7" fill="#111111" />
            </g>
            <g transform="translate(532, 130)">
              <circle cx="0" cy="-6" r="11" fill="#F9DF74" stroke="#111111" stroke-width="2" />
              <rect x="-2" y="4" width="4" height="7" fill="#111111" />
            </g>
            <g transform="translate(82, 375)">
              <circle cx="0" cy="-5" r="9" fill="#F9DF74" stroke="#111111" stroke-width="2" />
              <rect x="-2" y="3" width="4" height="6" fill="#111111" />
            </g>

            {route_svg}
            <g id="spotsLayer"></g>
            <g id="friendsLayer"></g>
          </g>
        </svg>

        <div class="popup-card" id="popupCard">
          <div class="popup-header">
            <span id="popupTitle"></span>
            <button class="close-btn" onclick="closePopup()">✕</button>
          </div>
          <div id="popupSub" style="font-size:12px; font-weight:700; color:#9A2F6B; margin-top:2px;"></div>
          <div id="popupInfo" style="font-size:12.5px; margin-top:5px; color:#111111;"></div>
        </div>
      </div>

      <script>
        const spots = {spots_json};
        const friends = {friends_json};
        const catColors = {cat_colors_json};

        const svgNS = "http://www.w3.org/2000/svg";
        const spotsLayer = document.getElementById("spotsLayer");
        const friendsLayer = document.getElementById("friendsLayer");

        spots.forEach(s => {{
          const g = document.createElementNS(svgNS, "g");
          g.setAttribute("transform", `translate(${{s.x}}, ${{s.y}})`);
          g.setAttribute("class", "spot-group");

          const bg = catColors[s.category] || "#F9DF74";
          const pillW = Math.max(84, s.short.length * 7.4 + 24);

          g.innerHTML = `
            <circle cx="2" cy="3" r="19" fill="#111111" />
            <circle cx="0" cy="0" r="19" fill="${{bg}}" stroke="#111111" stroke-width="2" />
            <text x="0" y="6" text-anchor="middle" font-size="17">${{s.icon}}</text>
            <rect x="${{-pillW/2 + 2}}" y="22" width="${{pillW}}" height="18" rx="9" fill="#111111" />
            <rect x="${{-pillW/2}}" y="20" width="${{pillW}}" height="18" rx="9" fill="#F9F4E8" stroke="#111111" stroke-width="2" />
            <text x="0" y="32.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#111111">${{s.short}}</text>
          `;

          g.addEventListener("click", (e) => {{
            e.stopPropagation();
            showPopup(
              `${{s.icon}} ${{s.name}}`,
              `${{s.category}} • ${{s.status}}`,
              s.info
            );
          }});
          spotsLayer.appendChild(g);
        }});

        friends.forEach(f => {{
          const g = document.createElementNS(svgNS, "g");
          g.setAttribute("transform", `translate(${{f.x}}, ${{f.y}})`);
          g.setAttribute("class", "spot-group");
          g.innerHTML = `
            <rect x="-28" y="-34" width="56" height="20" rx="10" fill="#9A2F6B" stroke="#111111" stroke-width="2" />
            <text x="0" y="-20" text-anchor="middle" font-size="10" font-weight="700" fill="#F9F4E8">🛸 ${{f.name}}</text>
          `;
          g.addEventListener("click", (e) => {{
            e.stopPropagation();
            showPopup(
              `🛸 ${{f.name}} (${{f.last_seen}})`,
              `Ort: ${{f.spot}}`,
              f.status
            );
          }});
          friendsLayer.appendChild(g);
        }});

        function showPopup(title, sub, info) {{
          document.getElementById("popupTitle").innerText = title;
          document.getElementById("popupSub").innerText = sub;
          document.getElementById("popupInfo").innerText = info;
          document.getElementById("popupCard").style.display = "block";
        }}

        function closePopup() {{
          document.getElementById("popupCard").style.display = "none";
        }}

        let scale = 1;
        let panX = 0;
        let panY = 0;
        let isDragging = false;
        let startX = 0;
        let startY = 0;

        const viewport = document.getElementById("viewport");
        const wrapper = document.getElementById("mapWrapper");

        function updateTransform() {{
          viewport.setAttribute("transform", `translate(${{panX}}, ${{panY}}) scale(${{scale}})`);
        }}

        function zoomMap(delta) {{
          scale = Math.min(2.6, Math.max(0.8, scale + delta));
          updateTransform();
        }}

        function resetMap() {{
          scale = 1;
          panX = 0;
          panY = 0;
          updateTransform();
          closePopup();
        }}

        wrapper.addEventListener("wheel", (e) => {{
          e.preventDefault();
          zoomMap(e.deltaY < 0 ? 0.15 : -0.15);
        }});

        wrapper.addEventListener("mousedown", (e) => {{
          isDragging = true;
          startX = e.clientX - panX;
          startY = e.clientY - panY;
        }});

        window.addEventListener("mousemove", (e) => {{
          if (!isDragging) return;
          panX = e.clientX - startX;
          panY = e.clientY - startY;
          updateTransform();
        }});

        window.addEventListener("mouseup", () => {{
          isDragging = false;
        }});

        wrapper.addEventListener("touchstart", (e) => {{
          if (e.touches.length === 1) {{
            isDragging = true;
            startX = e.touches[0].clientX - panX;
            startY = e.touches[0].clientY - panY;
          }}
        }});

        wrapper.addEventListener("touchmove", (e) => {{
          if (!isDragging || e.touches.length !== 1) return;
          panX = e.touches[0].clientX - startX;
          panY = e.touches[0].clientY - startY;
          updateTransform();
        }});

        wrapper.addEventListener("touchend", () => {{
          isDragging = false;
        }});
      </script>
    </body>
    </html>
    """
    components.html(html_code, height=465, scrolling=False)


# ==========================================
# PBI 01: STARTSCREEN & PBI 02: TICKETSCANNER
# ==========================================
if not st.session_state.logged_in:
    st.markdown(
        """
        <div class="brutal-card-yellow">
            <span class="sticker-pink">KLANGFELD '26 // LIVE GUIDE</span>
            <div class="hero-title">FIND YOUR WAY,<br>KEEP THE VIBE.</div>
            <p style="margin-top:8px; font-size:0.95rem; color:#111111;">
                Dein Festival-Kompass für Essen, Toiletten, Gratis-Wasser, Crew Radar, Lost & Found & Laufwege.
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
                Scanne den QR-Code auf deinem Ticket oder nutze den Demo-Code <b>KLANG2026</b>.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    tab_code, tab_qr = st.tabs(["⌨️ Ticket-Code", "📷 QR-Code Scan"])

    with tab_code:
        name_input = st.text_input("Dein Name / Crew-Name", placeholder="z.B. Maya")
        code_input = st.text_input(
            "Ticket-Code",
            placeholder="KLANG2026",
            help="Nutze KLANG2026 für die Sprint-Demo",
        )
        if st.button("IN DIE APP STARTEN ⚡", use_container_width=True):
            if code_input.strip().upper() in ["KLANG2026", "EVENT2026", "TEST"]:
                st.session_state.logged_in = True
                st.session_state.user_name = (
                    name_input.strip() if name_input.strip() else "Maya"
                )
                st.session_state.ticket_id = code_input.strip().upper()
                st.session_state.active_page = "🏠 Home"
                st.rerun()
            else:
                st.error("Ungültiger Code — nutze für die Demo bitte KLANG2026.")

    with tab_qr:
        uploaded_qr = st.file_uploader(
            "Ticket QR-Code hochladen", type=["png", "jpg", "jpeg"]
        )
        if uploaded_qr is not None:
            st.image(uploaded_qr, caption="Ticket erkannt: Klangfeld Open Air '26")
            if st.button("QR-CODE BESTÄTIGEN ✅", use_container_width=True):
                st.session_state.logged_in = True
                st.session_state.user_name = "QR-Gast"
                st.session_state.ticket_id = "QR-KLANG26"
                st.session_state.active_page = "🏠 Home"
                st.rerun()
        else:
            if st.button("📷 DEMO-QR-SCAN STARTEN", use_container_width=True):
                st.session_state.logged_in = True
                st.session_state.user_name = "Maya"
                st.session_state.ticket_id = "QR-DEMO-01"
                st.session_state.active_page = "🏠 Home"
                st.rerun()

# ==========================================
# LOGGED-IN APP (HOME • MAP • CREW RADAR • FOUND)
# ==========================================
else:
    top_l, top_r = st.columns([3, 1])
    with top_l:
        st.markdown(
            f"""
            <span class="sticker-pink">TICKET: {st.session_state.ticket_id}</span>
            <div class="hero-title" style="font-size:2.35rem;">EVENTMATE</div>
            """,
            unsafe_allow_html=True,
        )
    with top_r:
        st.write("")
        if st.button("Exit"):
            st.session_state.logged_in = False
            st.rerun()

    n1, n2, n3, n4 = st.columns(4)
    with n1:
        if st.button("🏠 Home", use_container_width=True):
            st.session_state.active_page = "🏠 Home"
            st.rerun()
    with n2:
        if st.button("🗺️ Map", use_container_width=True):
            st.session_state.active_page = "🗺️ Map"
            st.rerun()
    with n3:
        if st.button("🛸 Crew", use_container_width=True):
            st.session_state.active_page = "🛸 Crew"
            st.rerun()
    with n4:
        if st.button("🔎 Found", use_container_width=True):
            st.session_state.active_page = "🔎 Found"
            st.rerun()

    if st.session_state.meetup_alert:
        st.markdown(
            f"""
            <div class="brutal-card-pink">
                <b>🚨 CREW RADAR CALL:</b> {st.session_state.meetup_alert}
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ------------------------------------------
    # VIEW 1: HOME DASHBOARD
    # ------------------------------------------
    if st.session_state.active_page == "🏠 Home":
        st.markdown(
            f"""
            <div class="brutal-card-yellow">
                <span class="sticker-sage">WILLKOMMEN ZURÜCK</span>
                <h2 style="margin:4px 0; color:#111111;">Hey {st.session_state.user_name} 👋</h2>
                <p style="margin:0; font-size:0.92rem; color:#111111;">
                    Schön, dass du beim <b>Klangfeld Open Air '26</b> bist! Hier ist dein Live-Überblick.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="brutal-card-sage">
                <span class="sticker-yellow">NEWS & WARNUNGEN</span>
                <div style="margin-top:6px; font-size:0.9rem; color:#111111;">
                    ⚠️ <b>WC Ost</b> aktuell voll (~12 Min.) → nutze <b>WC Nord</b> (~3 Min.)!<br>
                    💧 <b>Hitze-Tipp:</b> Gratis Trinkwasser an der <b>Water Bar</b> in der Mitte.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="brutal-card">
                <span class="sticker-pink">WHAT'S NEXT • TIMETABLE</span>
                <div style="margin-top:8px;">
                    <div style="padding-bottom:8px; border-bottom:1.5px dashed #111111;">
                        <b>🔥 JETZT (18:30 – 20:00):</b> Nina Chuba @ <b>Main Stage</b>
                    </div>
                    <div style="padding-top:8px;">
                        <b>⏭️ ALS NÄCHSTES (20:30 – 22:00):</b> Fred again.. @ <b>Main Stage</b><br>
                        <span style="font-size:0.82rem; color:#9A2F6B; font-weight:700;">
                            💡 Tipp: Spätestens 20:05 Uhr losgehen (~4 Min. Fußweg vom Food Court).
                        </span>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        btn_label = (
            "📅 GANZEN EVENTPLAN SCHLIESSEN ▲"
            if st.session_state.show_full_schedule
            else "📅 GANZEN EVENTPLAN ANZEIGEN ▼"
        )
        if st.button(btn_label, use_container_width=True):
            st.session_state.show_full_schedule = not st.session_state.show_full_schedule
            st.rerun()

        if st.session_state.show_full_schedule:
            st.markdown("#### 🗓️ Vollständiger Eventplan")
            for item in EVENT_SCHEDULE:
                st.markdown(
                    f"""
                    <div class="brutal-card" style="padding:12px 16px;">
                        <div style="display:flex; justify-content:space-between; align-items:center;">
                            <span class="sticker-yellow" style="margin:0;">⏰ {item['time']}</span>
                            <span style="font-size:0.8rem; font-weight:700; color:#9A2F6B;">{item['stage']}</span>
                        </div>
                        <div style="font-size:1.05rem; font-weight:700; margin-top:6px;">{item['act']}</div>
                        <div style="font-size:0.84rem; color:#111111;">{item['note']}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        st.markdown(
            """
            <div class="brutal-card-blue" style="margin-top:10px;">
                <span class="sticker-yellow">OUTFIT & WETTER-CHECK</span>
                <h4 style="margin:6px 0 4px 0;">🧥 Wie soll ich mich anziehen?</h4>
                <p style="font-size:0.88rem; margin:0; color:#111111;">
                    <b>Tagsüber 24°C Sonne</b> → T-Shirt, Sonnenbrille & Sonnencreme.<br>
                    <b>Ab 21:00 Uhr 13°C & Wind</b> → Leichte Regen-/Windjacke zum Umbinden & bequeme, feste Sneaker (Wiese kann abends feucht werden!).<br>
                    <b>Taschen-Regel:</b> Max. DIN-A4 Bauchtasche / Beutel erlaubt.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            f"""
            <div class="brutal-card-pink">
                <span class="sticker-berry">🛸 CREW RADAR ({len(st.session_state.friends)} ONLINE)</span>
                <p style="font-size:0.88rem; margin:6px 0 0 0;">
                    🛸 <b>Lina</b> @ <i>Food Court Süd</i> • <b>Tom</b> @ <i>Main Stage</i> • <b>Sara</b> @ <i>Water Bar</i>.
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

        render_interactive_map(
            filtered_spots, st.session_state.friends, start_spot, end_spot
        )

        st.markdown("### 🎪 Alle Spots & Angebote")
        for spot in filtered_spots:
            badge_text_color = "#F9F4E8" if spot["tag_color"] == "#9A2F6B" else "#111111"
            st.markdown(
                f"""
                <div class="brutal-card">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <span style="font-size:1.1rem; font-weight:700;">{spot['icon']} {spot['name']}</span>
                        <span style="background:{spot['tag_color']}; color:{badge_text_color}; border:2px solid #111111; border-radius:999px; padding:2px 10px; font-size:0.75rem; font-weight:700;">
                            {spot['status']}
                        </span>
                    </div>
                    <div style="font-size:0.82rem; font-weight:700; color:#9A2F6B; margin-top:2px;">
                        {spot['category']} • {spot['subtitle']}
                    </div>
                    <p style="margin:6px 0 0 0; font-size:0.88rem; color:#111111;">
                        {spot['info']}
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
            """
            <div class="brutal-card-yellow">
                <span class="sticker-pink">CREW RADAR • OFFLINE-READY</span>
                <h3 style="margin:6px 0 4px 0; color:#111111;">🛸 Crew Radar & Sammelruf</h3>
                <p style="margin:0; font-size:0.88rem; color:#111111;">
                    Sieh den letzten Standort deiner Crew oder rufe alle mit einem Klick zusammen, falls ihr euch verliert!
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        meetup_spot = st.selectbox(
            "Treffpunkt auswählen:",
            ["MEETING POINT (Pink Tower)", "WATER BAR (Mitte)", "FOOD COURT SÜD", "GATE SÜD / EXIT"],
        )
        if st.button("🚨 CREW ZUM TREFFPUNKT RUFEN!", use_container_width=True):
            st.session_state.meetup_alert = (
                f"{st.session_state.user_name} hat die Crew zum **{meetup_spot}** gerufen! 📲"
            )
            st.rerun()

        if st.session_state.meetup_alert:
            if st.button("✅ Sammelruf beenden", use_container_width=True):
                st.session_state.meetup_alert = None
                st.rerun()

        st.markdown("#### 📍 Aktuelle Standorte deiner Crew")
        for f in st.session_state.friends:
            st.markdown(
                f"""
                <div class="brutal-card">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <span style="font-size:1.05rem; font-weight:700;">🛸 {f['name']}</span>
                        <span class="sticker-sage" style="margin:0;">{f['last_seen']}</span>
                    </div>
                    <div style="font-size:0.85rem; font-weight:700; color:#9A2F6B; margin-top:4px;">
                        📍 {f['spot']}
                    </div>
                    <div style="font-size:0.85rem; color:#111111; margin-top:2px;">
                        {f['status']}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("#### ➕ Freund:in zum Crew Radar hinzufügen")
        with st.form("add_friend_form", clear_on_submit=True):
            new_friend_name = st.text_input("Name oder Ticket-ID", placeholder="z.B. Jonas")
            new_friend_spot = st.selectbox("Aktueller Ort (Simulation)", [s["name"] for s in SPOTS])
            submitted = st.form_submit_button("Zur Crew hinzufügen ➕")
            if submitted and new_friend_name.strip():
                spot_obj = next(s for s in SPOTS if s["name"] == new_friend_spot)
                st.session_state.friends.append(
                    {
                        "name": new_friend_name.strip(),
                        "spot": new_friend_spot,
                        "last_seen": "Gerade hinzugefügt",
                        "status": "Neu im Crew Radar 🎉",
                        "x": spot_obj["x"] + 15,
                        "y": spot_obj["y"] + 15,
                    }
                )
                st.rerun()

    # ------------------------------------------
    # VIEW 4: LOST & FOUND (MESSAGE + PHOTO)
    # ------------------------------------------
    elif st.session_state.active_page == "🔎 Found":
        st.markdown(
            """
            <div class="brutal-card-yellow">
                <span class="sticker-sage">COMMUNITY BOARD</span>
                <h3 style="margin:6px 0 4px 0; color:#111111;">🔎 Lost & Found</h3>
                <p style="margin:0; font-size:0.88rem; color:#111111;">
                    Etwas gefunden oder verloren? Hinterlasse eine Nachricht und lade optional ein Foto hoch.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        with st.form("lost_found_form", clear_on_submit=True):
            lf_type = st.radio("Meldungstyp:", ["GEFUNDEN", "GESUCHT"], horizontal=True)
            lf_title = st.text_input("Was wurde gefunden / verloren?", placeholder="z.B. Schwarze Stofftasche mit Schlüssel")
            lf_location = st.text_input("Ort / Abgabeort", placeholder="z.B. Nähe Water Bar oder Awareness")
            lf_photo = st.file_uploader("Foto hochladen (optional)", type=["png", "jpg", "jpeg"])
            lf_submit = st.form_submit_button("Meldung posten 📢")

            if lf_submit and lf_title.strip():
                encoded_img = None
                if lf_photo is not None:
                    encoded_img = base64.b64encode(lf_photo.getvalue()).decode("utf-8")

                st.session_state.lost_found_items.insert(
                    0,
                    {
                        "type": lf_type,
                        "title": lf_title.strip(),
                        "location": lf_location.strip() if lf_location.strip() else "Festivalgelände",
                        "author": st.session_state.user_name,
                        "time": "Gerade eben",
                        "img_b64": encoded_img,
                    },
                )
                st.rerun()

        st.markdown("#### 📋 Aktuelle Meldungen")
        for entry in st.session_state.lost_found_items:
            badge_class = "sticker-sage" if entry["type"] == "GEFUNDEN" else "sticker-berry"
            img_html = ""
            if entry["img_b64"]:
                img_html = f'<img src="data:image/png;base64,{entry["img_b64"]}" style="width:100%; max-height:220px; object-fit:cover; border-radius:14px; border:2px solid #111111; margin-top:8px;" />'

            st.markdown(
                f"""
                <div class="brutal-card">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <span class="{badge_class}" style="margin:0;">{entry['type']}</span>
                        <span style="font-size:0.78rem; font-weight:700; color:#111111;">{entry['time']} • {entry['author']}</span>
                    </div>
                    <div style="font-size:1.05rem; font-weight:700; margin-top:8px;">{entry['title']}</div>
                    <div style="font-size:0.84rem; color:#9A2F6B; font-weight:600; margin-top:2px;">📍 {entry['location']}</div>
                    {img_html}
                </div>
                """,
                unsafe_allow_html=True,
            )