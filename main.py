# ============================================================
#   main.py
# ============================================================
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(
    page_title="Raithu Mitra AI",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="collapsed"
)

if "app_language" not in st.session_state:
    st.session_state["app_language"] = "English"

groq_key = os.getenv("GROQ_API_KEY")
if not groq_key or groq_key == "your_groq_api_key_here":
    st.error("⚠️ Groq API Key not found! Add it to your .env file and restart.")
    st.stop()

home_page    = st.Page("pages/home.py",            title="Home",                  icon="🏠", default=True)
disease_page = st.Page("pages/crop_disease.py",    title="Crop Disease Detector", icon="🌾")
chatbot_page = st.Page("pages/farming_chatbot.py", title="Farming Chatbot",       icon="💬")
rag_page     = st.Page("pages/rag_chatbot.py",     title="RAG Chatbot",           icon="🧠")
upload_page  = st.Page("pages/upload_docs.py",     title="Upload Documents",      icon="📁")

pg = st.navigation(
    [home_page, disease_page, chatbot_page, rag_page, upload_page],
    position="hidden"
)
pg.run()