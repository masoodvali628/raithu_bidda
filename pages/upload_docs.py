# ============================================================
#   pages/upload_docs.py — Manage Knowledge Base Documents
# ============================================================
import streamlit as st
import os
from utils.rag_helper import create_vector_store, get_rag_chain
from utils.navbar import render_navbar

render_navbar(active="docs")

st.markdown("""
<div class="page-header">
    <div class="page-header-icon">📁</div>
    <div>
        <div class="page-header-title">Manage Knowledge Base</div>
        <div class="page-header-sub">Upload PDFs here to add them permanently to the RAG knowledge base</div>
    </div>
</div>
""", unsafe_allow_html=True)

left_col, right_col = st.columns([3, 2], gap="large")

# ══ LEFT: Upload + file list ══════════════════════════════════
with left_col:

    # ── Upload ────────────────────────────────────────────────
    st.markdown('<div class="white-card"><div class="card-title">📤 Upload Documents</div>', unsafe_allow_html=True)

    uploaded_files = st.file_uploader(
        "Upload PDFs or TXT files",
        type=["pdf", "txt"],
        accept_multiple_files=True,
        label_visibility="collapsed"
    )

    if uploaded_files:
        st.success(f"✅ {len(uploaded_files)} file(s) selected!")
        os.makedirs("data", exist_ok=True)
        for file in uploaded_files:
            with open(os.path.join("data", file.name), "wb") as f:
                f.write(file.getvalue())
            st.markdown(
                f'<div style="background:#f0fdf4;border:1.5px solid #d1fae5;border-radius:8px;'
                f'padding:8px 12px;margin-bottom:6px;font-size:0.78rem;color:#166534">'
                f'📄 {file.name} <span style="float:right">✓ Saved</span></div>',
                unsafe_allow_html=True
            )

        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("🔄 Update Knowledge Base", type="primary", use_container_width=True):
            with st.spinner("🧠 Indexing documents into FAISS..."):
                st.session_state["vector_store"] = create_vector_store()
                st.session_state["rag_chain"] = get_rag_chain(st.session_state["vector_store"])
                st.session_state["rag_language"] = st.session_state.get("app_language", "English")
            st.success("✅ Knowledge base updated! Go to RAG Chatbot to ask questions.")
            st.balloons()
    else:
        st.info("👆 Select PDF or TXT files to upload")

    st.markdown('</div>', unsafe_allow_html=True)

    # ── Existing docs ─────────────────────────────────────────
    st.markdown('<div class="white-card"><div class="card-title">📚 Documents in Knowledge Base</div>', unsafe_allow_html=True)

    data_folder = "data"
    if os.path.exists(data_folder):
        files = [f for f in os.listdir(data_folder) if f.endswith((".pdf", ".txt"))]
        if files:
            for f in files:
                c1, c2 = st.columns([5, 1])
                with c1:
                    st.markdown(
                        f'<div style="background:#f0fdf4;border:1.5px solid #d1fae5;border-radius:8px;'
                        f'padding:8px 12px;font-size:0.78rem;color:#166534">📄 {f}</div>',
                        unsafe_allow_html=True
                    )
                with c2:
                    if st.button("🗑️", key=f"del_{f}", help=f"Delete {f}"):
                        os.remove(os.path.join(data_folder, f))
                        # Refresh vector store after deletion
                        st.session_state["vector_store"] = create_vector_store()
                        st.session_state["rag_chain"] = None
                        st.rerun()
        else:
            st.info("No custom documents yet. Using built-in farming knowledge base.")
    else:
        st.info("No custom documents yet. Using built-in farming knowledge base.")

    st.markdown('</div>', unsafe_allow_html=True)

# ══ RIGHT: Guide ══════════════════════════════════════════════
with right_col:

    # How it works
    st.markdown('<div class="white-card"><div class="card-title">⚙️ How It Works</div>', unsafe_allow_html=True)
    steps = [
        ("📤", "Upload your PDF or TXT file"),
        ("💾", "Click Update Knowledge Base"),
        ("🧠", "AI splits & indexes into FAISS"),
        ("🔍", "Go to RAG Chatbot page"),
        ("💬", "Ask questions about your document"),
        ("⚡", "Groq LLaMA answers instantly"),
    ]
    for icon, step in steps:
        st.markdown(
            f'<div style="display:flex;align-items:center;gap:10px;padding:8px 0;'
            f'border-bottom:1px solid #d1fae5">'
            f'<span style="font-size:1.1rem">{icon}</span>'
            f'<span style="font-size:0.78rem;color:#166534">{step}</span></div>',
            unsafe_allow_html=True
        )
    st.markdown('</div>', unsafe_allow_html=True)

    # What to upload
    st.markdown('<div class="white-card"><div class="card-title">💡 What to Upload</div>', unsafe_allow_html=True)
    items = [
        ("📋", "Govt Scheme PDFs", "PM-KISAN, Fasal Bima"),
        ("🌾", "Crop Manuals", "KVK production guides"),
        ("🧪", "Soil Reports", "Soil health card data"),
        ("💊", "Pesticide Guides", "Disease management"),
        ("📊", "Market Reports", "Mandi price reports"),
        ("📝", "Custom Notes", "Your own knowledge"),
    ]
    for icon, title, desc in items:
        st.markdown(
            f'<div style="background:#f0fdf4;border:1.5px solid #d1fae5;border-radius:9px;'
            f'padding:10px 12px;margin-bottom:7px">'
            f'<span style="font-size:1rem">{icon}</span> '
            f'<strong style="font-size:0.78rem;color:#14532d">{title}</strong>'
            f'<div style="font-size:0.72rem;color:#6b9e6b;margin-top:2px">{desc}</div></div>',
            unsafe_allow_html=True
        )
    st.markdown('</div>', unsafe_allow_html=True)

    # Go to RAG button
    if st.button("🧠 Go to RAG Chatbot →", type="primary", use_container_width=True):
        st.switch_page("pages/rag_chatbot.py")