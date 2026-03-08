# 🌾 Raithu Bidda AI

> Complete AI Farming Assistant for Indian Farmers
> Built with: **Python · Streamlit · Groq · LangChain · FAISS**
> ❌ No JavaScript · No HTML · No React · 100% Python

## 📁 Project Structure

```
raithu_bidda/
├── main.py                    ← Entry point
├── .env                       ← Your API key (never push!)
├── .env.example               ← Template (safe to push)
├── .gitignore                 ← Hides .env from GitHub
├── requirements.txt           ← All Python packages
├── data/                      ← Upload your farming PDFs here
├── pages/
│   ├── home.py                ← Home page
│   ├── crop_disease.py        ← Crop Disease Detector
│   ├── farming_chatbot.py     ← Farming Chatbot
│   ├── rag_chatbot.py         ← RAG Chatbot
│   └── upload_docs.py         ← Upload Documents
└── utils/
    ├── __init__.py            ← Empty file
    ├── llm_helper.py          ← Groq API for disease + chat
    └── rag_helper.py          ← LangChain + FAISS + Groq RAG
```

## 🚀 Quick Start

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/raithu_bidda.git
cd raithu_bidda

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Mac/Linux

# 3. Install packages
pip install -r requirements.txt

# 4. Setup API key
cp .env.example .env
# Open .env and paste your Groq API key
# Get free key at: https://console.groq.com

# 5. Run the app
streamlit run main.py
```

## ✨ Features

| Page | Feature |
|------|---------|
| 🏠 Home | Overview + quick demo |
| 🌿 Crop Disease Detector | Upload leaf image → AI detects disease |
| 🤖 Farming Chatbot | Chat about crops, soil, schemes |
| 🧠 RAG Chatbot | LangChain + FAISS knowledge base |
| 📄 Upload Documents | Add your own farming PDFs |

## 🛠️ Tech Stack

- **Python** — Only language used
- **Streamlit** — UI framework
- **Groq** — Free & fast LLM (LLaMA3)
- **LangChain** — RAG pipeline
- **FAISS** — Vector store
- **HuggingFace** — Free embeddings

## 🔐 API Key

Get your free Groq API key at: https://console.groq.com