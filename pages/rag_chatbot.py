# ============================================================
#   pages/rag_chatbot.py — RAG Chatbot with PDF Upload
# ============================================================
import streamlit as st
from utils.rag_helper import create_vector_store, get_rag_chain, ask_farming_question
from utils.navbar import render_navbar
import os

render_navbar(active="rag")

language = st.session_state.get("app_language", "English")

left_col, chat_col = st.columns([1, 3], gap="small")

# ══ LEFT PANEL ════════════════════════════════════════════════
with left_col:
    st.markdown('<div class="panel-section-title">🌐 Language</div>', unsafe_allow_html=True)
    lang_options = ["English", "Hindi", "Telugu", "Tamil", "Marathi"]
    language = st.selectbox("Lang", lang_options,
        index=lang_options.index(language) if language in lang_options else 0,
        label_visibility="collapsed")
    st.session_state["app_language"] = language

    st.divider()

    # ── PDF Upload directly in RAG page ──────────────────────
    st.markdown('<div class="panel-section-title">📄 Upload PDF to Chat</div>', unsafe_allow_html=True)

    uploaded_files = st.file_uploader(
        "Upload PDFs",
        type=["pdf", "txt"],
        accept_multiple_files=True,
        label_visibility="collapsed",
        key="rag_uploader"
    )

    if uploaded_files:
        os.makedirs("data", exist_ok=True)
        for file in uploaded_files:
            file_path = os.path.join("data", file.name)
            with open(file_path, "wb") as f:
                f.write(file.getvalue())

        if st.button("🔄 Load into Knowledge Base", type="primary", use_container_width=True):
            with st.spinner("🧠 Indexing PDFs into FAISS..."):
                st.session_state["vector_store"] = create_vector_store()
                st.session_state["rag_chain"] = get_rag_chain(
                    st.session_state["vector_store"], language
                )
                st.session_state["rag_language"] = language
            st.success(f"✅ {len(uploaded_files)} file(s) loaded! Ask questions below.")

    # Show currently loaded docs
    data_folder = "data"
    if os.path.exists(data_folder):
        files = [f for f in os.listdir(data_folder) if f.endswith((".pdf", ".txt"))]
        if files:
            st.divider()
            st.markdown('<div class="panel-section-title">📚 Loaded Documents</div>', unsafe_allow_html=True)
            for f in files:
                st.markdown(
                    f'<div style="background:#f0fdf4;border:1.5px solid #d1fae5;border-radius:8px;'
                    f'padding:6px 10px;margin-bottom:5px;font-size:0.72rem;color:#166534">📄 {f}</div>',
                    unsafe_allow_html=True
                )

    st.divider()
    st.markdown('<div class="panel-section-title">⚡ Quick Questions</div>', unsafe_allow_html=True)
    for q in [
        "Best crop for black soil?", "How to apply PM-KISAN?",
        "Drip irrigation subsidy?", "Wheat cultivation guide?",
        "How to treat aphids?", "What is Fasal Bima?",
        "Organic fertilizer tips?", "Kharif season crops?"
    ]:
        if st.button(q, use_container_width=True, key=f"rq_{q}"):
            st.session_state["rag_quick_input"] = q

    st.divider()
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state["rag_messages"] = []
        st.session_state["rag_chain"] = None
        st.rerun()

# ══ CHAT AREA ═════════════════════════════════════════════════
with chat_col:
    st.markdown("""
    <div class="page-header">
        <div class="page-header-icon">🧠</div>
        <div>
            <div class="page-header-title">RAG Farming Chatbot</div>
            <div class="page-header-sub">Upload a PDF on the left → then ask questions about it here</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Init vector store & chain ─────────────────────────────
    if "vector_store" not in st.session_state:
        with st.spinner("🔄 Loading farming knowledge base..."):
            st.session_state["vector_store"] = create_vector_store()

    if "rag_chain" not in st.session_state or st.session_state.get("rag_language") != language:
        st.session_state["rag_chain"] = get_rag_chain(
            st.session_state["vector_store"], language
        )
        st.session_state["rag_language"] = language

    if "rag_messages" not in st.session_state:
        st.session_state["rag_messages"] = [{
            "role": "assistant",
            "content": (
                "🧠 Namaste! I am Raithu Mitra RAG AI!\n\n"
                "📄 **Upload a PDF** on the left panel and click **Load into Knowledge Base** "
                "— then ask me anything from your document!\n\n"
                "I also have a built-in farming knowledge base you can ask from right away. 🌾"
            )
        }]

    # ── Render messages ───────────────────────────────────────
    for msg in st.session_state["rag_messages"]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # ── Quick question trigger ────────────────────────────────
    if st.session_state.get("rag_quick_input"):
        user_input = st.session_state.pop("rag_quick_input")
        st.session_state["rag_messages"].append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)
        with st.chat_message("assistant"):
            with st.spinner("🔍 Searching knowledge base..."):
                reply = ask_farming_question(
                    st.session_state["rag_chain"], user_input, language
                )
            st.markdown(reply)
        st.session_state["rag_messages"].append({"role": "assistant", "content": reply})
        st.rerun()

    # ── Chat input ────────────────────────────────────────────
    if user_input := st.chat_input("Upload a PDF first, then ask questions about it..."):
        st.session_state["rag_messages"].append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)
        with st.chat_message("assistant"):
            with st.spinner("🔍 Searching knowledge base..."):
                reply = ask_farming_question(
                    st.session_state["rag_chain"], user_input, language
                )
            st.markdown(reply)
        st.session_state["rag_messages"].append({"role": "assistant", "content": reply})
        st.rerun()