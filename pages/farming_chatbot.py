# ============================================================
#   pages/farming_chatbot.py
# ============================================================
import streamlit as st
from utils.llm_helper import farming_chat
from utils.navbar import render_navbar

render_navbar(active="chatbot")

translations = {
    "English": {"title":"Smart Farming Chatbot","subtitle":"Ask anything about crops, soil, pests, irrigation or government schemes","input":"Ask about crops, soil, pests...","thinking":"Thinking...","welcome":"🌾 Namaste! I am Raithu Mitra AI.\n\nAsk me anything about crops, soil, fertilizers, pests, or government schemes!"},
    "Hindi":   {"title":"स्मार्ट खेती चैटबॉट","subtitle":"फसल, मिट्टी, कीट या सरकारी योजनाओं के बारे में पूछें","input":"खेती से जुड़ा सवाल पूछें...","thinking":"सोच रहा है...","welcome":"🌾 नमस्ते! मैं Raithu Mitra AI हूँ।"},
    "Telugu":  {"title":"స్మార్ట్ ఫార్మింగ్ చాట్‌బాట్","subtitle":"పంటలు, మట్టి, పురుగులు గురించి అడగండి","input":"వ్యవసాయం గురించి అడగండి...","thinking":"ఆలోచిస్తోంది...","welcome":"🌾 నమస్తే! నేను Raithu Mitra AI."},
    "Tamil":   {"title":"விவசாய சாட்பாட்","subtitle":"பயிர்கள், மண் பற்றி கேளுங்கள்","input":"விவசாயம் பற்றி கேளுங்கள்...","thinking":"யோசிக்கிறது...","welcome":"🌾 வணக்கம்! நான் Raithu Mitra AI."},
    "Marathi": {"title":"शेती चॅटबॉट","subtitle":"पिके, माती, सरकारी योजनांबद्दल विचारा","input":"शेतीबद्दल विचारा...","thinking":"विचार करत आहे...","welcome":"🌾 नमस्कार! मी Raithu Mitra AI."},
}

language = st.session_state.get("app_language", "English")
t = translations.get(language, translations["English"])

left_col, chat_col = st.columns([1, 3], gap="small")

with left_col:
    st.markdown('<div class="panel-section-title">🌐 Language</div>', unsafe_allow_html=True)
    lang_options = ["English", "Hindi", "Telugu", "Tamil", "Marathi"]
    language = st.selectbox("Lang", lang_options, index=lang_options.index(language) if language in lang_options else 0, label_visibility="collapsed")
    st.session_state["app_language"] = language
    t = translations.get(language, translations["English"])

    st.divider()
    st.markdown('<div class="panel-section-title">⚡ Quick Questions</div>', unsafe_allow_html=True)
    for q in ["Best crop for black soil?","How to treat aphids?","PM-KISAN eligibility?","Drip irrigation cost?","Organic fertilizer tips?","What is Fasal Bima?","Improve soil health?","Best time to sow wheat?"]:
        if st.button(q, use_container_width=True, key=f"cq_{q}"):
            st.session_state["chatbot_quick_input"] = q

    st.divider()
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state["chatbot_messages"] = []
        st.rerun()

with chat_col:
    st.markdown(f"""<div class="page-header">
        <div class="page-header-icon">💬</div>
        <div><div class="page-header-title">{t['title']}</div>
        <div class="page-header-sub">{t['subtitle']}</div></div>
    </div>""", unsafe_allow_html=True)

    if "chatbot_messages" not in st.session_state:
        st.session_state["chatbot_messages"] = [{"role":"assistant","content":t["welcome"]}]

    for msg in st.session_state["chatbot_messages"]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if st.session_state.get("chatbot_quick_input"):
        user_input = st.session_state.pop("chatbot_quick_input")
        st.session_state["chatbot_messages"].append({"role":"user","content":user_input})
        with st.chat_message("user"): st.markdown(user_input)
        with st.chat_message("assistant"):
            with st.spinner(t["thinking"]):
                reply = farming_chat(st.session_state["chatbot_messages"], language=language)
            st.markdown(reply)
        st.session_state["chatbot_messages"].append({"role":"assistant","content":reply})

    if user_input := st.chat_input(t["input"]):
        st.session_state["chatbot_messages"].append({"role":"user","content":user_input})
        with st.chat_message("user"): st.markdown(user_input)
        with st.chat_message("assistant"):
            with st.spinner(t["thinking"]):
                reply = farming_chat(st.session_state["chatbot_messages"], language=language)
            st.markdown(reply)
        st.session_state["chatbot_messages"].append({"role":"assistant","content":reply})