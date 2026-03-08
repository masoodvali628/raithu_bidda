# ============================================================
#   utils/navbar.py — Shared Top Navigation Bar
# ============================================================
import streamlit as st

def render_navbar(active: str):
    """
    active: "home" | "disease" | "chatbot" | "rag" | "docs"
    """
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif !important;
        background-color: #f0f7f0 !important;
        color: #1a3a1a !important;
    }
    #MainMenu, footer, header { visibility: hidden; }
    [data-testid="collapsedControl"] { display: none; }
    section[data-testid="stSidebar"] { display: none !important; }
    .block-container { padding-top: 0 !important; }

    .page-header {
        background: linear-gradient(135deg,#16a34a,#059669);
        border-radius: 14px; padding: 18px 24px; margin: 20px 0 18px 0;
        display: flex; align-items: center; gap: 14px; color:#fff;
        box-shadow: 0 4px 16px rgba(22,163,74,0.18);
    }
    .page-header-icon  { font-size: 2rem; }
    .page-header-title { font-family:'Nunito',sans-serif; font-size:1.1rem; font-weight:800; margin-bottom:2px; }
    .page-header-sub   { font-size: 0.75rem; opacity: 0.88; }

    .white-card {
        background:#fff; border:1.5px solid #d1fae5; border-radius:14px;
        padding:20px 18px; margin-bottom:16px; box-shadow:0 2px 10px rgba(22,163,74,0.06);
    }
    .card-title {
        font-family:'Nunito',sans-serif; font-size:0.88rem; font-weight:800;
        color:#14532d; margin-bottom:12px;
    }
    .panel-section-title {
        font-family:'Nunito',sans-serif; font-size:0.7rem; font-weight:800;
        color:#14532d; text-transform:uppercase; letter-spacing:1px; margin-bottom:8px;
    }
    div[data-testid="stButton"] button {
        background: #f0fdf4 !important; border: 1.5px solid #d1fae5 !important;
        border-radius: 9px !important; color: #166534 !important;
        font-size: 0.75rem !important; font-weight: 600 !important;
        transition: all 0.18s !important; text-align: left !important;
    }
    div[data-testid="stButton"] button:hover {
        background: #dcfce7 !important; border-color: #6ee7b7 !important;
    }
    div[data-testid="stButton"] button[kind="primary"] {
        background: linear-gradient(135deg,#16a34a,#15803d) !important;
        border: none !important; color: #fff !important;
        font-weight: 700 !important; font-size: 0.85rem !important;
        text-align: center !important;
    }
    div[data-testid="stSelectbox"] > div > div {
        background:#fff !important; border:1.5px solid #bbf7d0 !important;
        border-radius:9px !important; font-size:0.82rem !important; color:#16a34a !important;
    }
    div[data-testid="stMetric"] {
        background:#f0fdf4 !important; border:1.5px solid #d1fae5 !important;
        border-radius:10px !important; padding:10px 14px !important;
    }
    div[data-testid="stMetricLabel"] { font-size:0.68rem !important; color:#6b9e6b !important; }
    div[data-testid="stMetricValue"] { font-size:1rem !important; color:#14532d !important; font-weight:700 !important; }
    div[data-testid="stAlert"] { border-radius:10px !important; font-size:0.8rem !important; }
    [data-testid="stChatMessage"] {
        background:#fff !important; border:1.5px solid #d1fae5 !important;
        border-radius:12px !important; margin-bottom:8px !important;
        box-shadow:0 2px 6px rgba(22,163,74,0.05) !important;
    }
    [data-testid="stChatInput"] {
        background:#fff !important; border:1.5px solid #bbf7d0 !important;
        border-radius:12px !important; box-shadow:0 2px 10px rgba(22,163,74,0.08) !important;
    }
    hr { border-color: #d1fae5 !important; }
    .app-footer {
        text-align:center; color:#9ca3af; font-size:0.72rem;
        padding:28px 0 12px; border-top:1px solid #d1fae5; margin-top:32px;
    }
    </style>
    """, unsafe_allow_html=True)

    # ── Navbar: brand + buttons in one clean row ──────────────
    pages = [
        ("🏠 Home",    "home",    "pages/home.py"),
        ("🌾 Disease", "disease", "pages/crop_disease.py"),
        ("💬 Chatbot", "chatbot", "pages/farming_chatbot.py"),
        ("🧠 RAG",     "rag",     "pages/rag_chatbot.py"),
        ("📁 Docs",    "docs",    "pages/upload_docs.py"),
    ]

    # Brand col + 5 nav cols + spacer
    cols = st.columns([1.8, 1, 1, 1, 1, 1, 2])

    with cols[0]:
        st.markdown("""
        <div style="display:flex;align-items:center;gap:9px;padding:4px 0;">
            <div style="width:34px;height:34px;border-radius:9px;background:linear-gradient(135deg,#16a34a,#15803d);
                display:flex;align-items:center;justify-content:center;font-size:1.1rem;">🌱</div>
            <span style="font-family:'Nunito',sans-serif;font-size:1.05rem;font-weight:800;color:#14532d;white-space:nowrap;">
                Raithu Mitra
            </span>
        </div>
        """, unsafe_allow_html=True)

    for i, (label, key, path) in enumerate(pages):
        with cols[i + 1]:
            # Active page gets green highlight via CSS targeting nth button
            is_active = (active == key)
            if is_active:
                st.markdown(f"""
                <style>
                div[data-testid="stHorizontalBlock"] > div:nth-child({i + 2})
                div[data-testid="stButton"] button {{
                    background: #dcfce7 !important;
                    color: #16a34a !important;
                    border-color: #6ee7b7 !important;
                    font-weight: 700 !important;
                }}
                </style>
                """, unsafe_allow_html=True)
            if st.button(label, key=f"nav_{key}", use_container_width=True):
                st.switch_page(path)