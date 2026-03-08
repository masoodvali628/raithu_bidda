# ============================================================
#   pages/crop_disease.py
# ============================================================
import streamlit as st
from PIL import Image
from utils.llm_helper import detect_crop_disease
from utils.navbar import render_navbar

render_navbar(active="disease")

st.markdown("""<div class="page-header">
    <div class="page-header-icon">🌾</div>
    <div><div class="page-header-title">Crop Disease Detector</div>
    <div class="page-header-sub">Upload a crop leaf photo → AI identifies disease and gives treatment advice</div></div>
</div>""", unsafe_allow_html=True)

lang_col, _ = st.columns([1, 3])
with lang_col:
    language = st.selectbox("Language", ["English","Hindi","Telugu","Tamil","Marathi"], label_visibility="collapsed")

st.divider()
col_left, col_right = st.columns([1, 1], gap="large")

with col_left:
    st.markdown('<div class="white-card"><div class="card-title">📤 Upload Leaf Image</div>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Choose image", type=["jpg","jpeg","png","webp"], label_visibility="collapsed")
    if uploaded_file:
        st.image(Image.open(uploaded_file), caption="Uploaded Leaf", use_container_width=True)
        analyze_btn = st.button("🔍 Analyze Disease", type="primary", use_container_width=True)
    else:
        st.info("👆 Upload a crop leaf photo to get started")
        analyze_btn = False
    st.markdown("""<div style="background:#f0fdf4;border:1.5px solid #d1fae5;border-radius:10px;padding:12px 14px;margin-top:12px">
        <div style="font-size:0.72rem;font-weight:700;color:#15803d;margin-bottom:6px">📌 Tips</div>
        <div style="font-size:0.72rem;color:#4b7a4b;line-height:1.8">📸 Use clear, well-lit photo<br>🍃 Focus on affected leaf<br>🚫 Avoid blurry images</div>
    </div></div>""", unsafe_allow_html=True)

with col_right:
    st.markdown('<div class="white-card"><div class="card-title">📊 Analysis Results</div>', unsafe_allow_html=True)
    if uploaded_file and analyze_btn:
        with st.spinner("🤖 Analyzing image..."):
            result = detect_crop_disease(image_bytes=uploaded_file.getvalue(), language=language)
        st.success("✅ Analysis Complete!")
        m1, m2, m3 = st.columns(3)
        with m1: st.metric("🌾 Crop", result.get("crop","Unknown"))
        with m2: st.metric("🦠 Disease", result.get("disease","Unknown"))
        with m3: st.metric("📊 Confidence", result.get("confidence","N/A"))
        severity = result.get("severity","Unknown")
        if severity == "None":     st.success(f"🟢 Severity: {severity} — Healthy!")
        elif severity == "Mild":   st.info(f"🔵 Severity: {severity}")
        elif severity == "Moderate": st.warning(f"🟡 Severity: {severity} — Act soon")
        elif severity == "Severe": st.error(f"🔴 Severity: {severity} — Immediate action!")
        if result.get("symptoms"):
            st.divider()
            st.markdown('<p style="font-weight:700;color:#14532d;font-size:0.82rem">⚠️ Symptoms</p>', unsafe_allow_html=True)
            for s in result["symptoms"]: st.markdown(f"• {s}")
        if result.get("treatment"):
            st.divider()
            st.markdown('<p style="font-weight:700;color:#14532d;font-size:0.82rem">💊 Treatment</p>', unsafe_allow_html=True)
            for i, s in enumerate(result["treatment"], 1): st.markdown(f"**{i}.** {s}")
        if result.get("prevention"):
            st.divider()
            st.markdown('<p style="font-weight:700;color:#14532d;font-size:0.82rem">🛡️ Prevention</p>', unsafe_allow_html=True)
            for s in result["prevention"]: st.markdown(f"• {s}")
        if result.get("organic_remedy"):
            st.divider()
            st.markdown('<p style="font-weight:700;color:#14532d;font-size:0.82rem">🌱 Organic Remedy</p>', unsafe_allow_html=True)
            st.success(result["organic_remedy"])
    else:
        st.markdown("""<div style="text-align:center;padding:40px 20px;color:#9ca3af">
            <div style="font-size:2.5rem;margin-bottom:12px">🔬</div>
            <div style="font-size:0.82rem;line-height:1.8">Results appear here after analysis.<br><br>
            1. Upload a leaf image<br>2. Select language<br>3. Click <b>Analyze Disease</b></div>
        </div>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)