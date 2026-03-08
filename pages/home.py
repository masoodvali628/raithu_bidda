# ============================================================
#   pages/home.py
# ============================================================
import streamlit as st
from PIL import Image
from utils.llm_helper import farming_chat
from utils.navbar import render_navbar

render_navbar(active="home")

if "app_language" not in st.session_state:
    st.session_state["app_language"] = "English"

col_lang, _ = st.columns([1, 3])
with col_lang:
    language = st.selectbox(
        "🌐 Language",
        ["English", "Hindi", "Telugu", "Tamil", "Marathi"],
        index=["English", "Hindi", "Telugu", "Tamil", "Marathi"].index(st.session_state["app_language"]),
        label_visibility="collapsed"
    )
    st.session_state["app_language"] = language

st.markdown("""
<div class="page-header">
    <div class="page-header-icon">👨‍🌾</div>
    <div>
        <div class="page-header-title">Welcome to Raithu Mitra AI 🌱</div>
        <div class="page-header-sub">Complete AI Farming Assistant — Groq · LangChain · FAISS · 5 Indian languages</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<p style="font-family:Nunito,sans-serif;font-weight:800;color:#14532d;font-size:1rem;margin-bottom:8px;">🔍 Ask a Quick Farming Question</p>', unsafe_allow_html=True)
search_input = st.text_input("Search", placeholder="e.g. Best crop for black soil? How to treat aphids?", label_visibility="collapsed")
if search_input:
    with st.spinner("🤖 Thinking..."):
        reply = farming_chat([{"role": "user", "content": search_input}], language=language)
    st.success(f"🤖 {reply}")

st.divider()
st.markdown('<p style="font-family:Nunito,sans-serif;font-weight:800;color:#14532d;font-size:1rem;margin-bottom:12px;">📌 Features</p>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4, gap="medium")
with col1:
    st.markdown("""<div class="white-card"><div class="card-title">🌾 Crop Disease Detector</div>
        <ul style="font-size:0.75rem;color:#4b7a4b;padding-left:16px;line-height:1.8">
        <li>📸 Upload leaf image</li><li>🤖 AI detects disease</li>
        <li>💊 Treatment steps</li><li>🌱 Organic remedies</li><li>🌐 5 languages</li></ul></div>""", unsafe_allow_html=True)
    demo_file = st.file_uploader("Upload leaf", type=["jpg","jpeg","png","webp"], key="home_img", label_visibility="collapsed")
    if demo_file:
        st.image(Image.open(demo_file), use_container_width=True)
        st.success("✅ Go to Disease tab!")

with col2:
    st.markdown("""<div class="white-card"><div class="card-title">💬 Farming Chatbot</div>
        <ul style="font-size:0.75rem;color:#4b7a4b;padding-left:16px;line-height:1.8">
        <li>💬 Ask about farming</li><li>🌾 Crops, soil, pests</li>
        <li>🏛️ Govt schemes</li><li>📈 Market rates</li><li>🌐 5 languages</li></ul></div>""", unsafe_allow_html=True)
    demo_chat = st.chat_input("Quick question...", key="home_chat")
    if demo_chat:
        with st.spinner("Thinking..."):
            reply = farming_chat([{"role": "user", "content": demo_chat}], language=language)
        st.success(f"🤖 {reply[:200]}...")

with col3:
    st.markdown("""<div class="white-card"><div class="card-title">🧠 RAG Chatbot</div>
        <ul style="font-size:0.75rem;color:#4b7a4b;padding-left:16px;line-height:1.8">
        <li>🔍 Knowledge base search</li><li>📄 Upload farming PDFs</li>
        <li>🗄️ FAISS vector search</li><li>⚡ Groq LLaMA</li><li>🌐 5 languages</li></ul></div>""", unsafe_allow_html=True)
    st.info("☝️ Click RAG in the top nav!")

with col4:
    st.markdown("""<div class="white-card"><div class="card-title">📁 Upload Documents</div>
        <ul style="font-size:0.75rem;color:#4b7a4b;padding-left:16px;line-height:1.8">
        <li>📋 Upload farming PDFs</li><li>🧠 AI indexes docs</li>
        <li>💬 RAG uses your docs</li><li>🏛️ Govt scheme PDFs</li><li>📊 Custom knowledge</li></ul></div>""", unsafe_allow_html=True)
    st.info("☝️ Click Docs in the top nav!")

st.markdown('<div class="app-footer">Built with ❤️ using Python · Streamlit · Groq · LangChain · FAISS</div>', unsafe_allow_html=True)