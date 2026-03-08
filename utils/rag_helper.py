# ============================================================
#   utils/rag_helper.py  — fixed for langchain 1.2.x
# ============================================================

import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

try:
    from langchain_huggingface import HuggingFaceEmbeddings
except ImportError:
    from langchain_community.embeddings import HuggingFaceEmbeddings

load_dotenv()

# ── LLM ───────────────────────────────────────────────────────
llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile",
    temperature=0.3,
    max_tokens=1024,
)

# ── Embeddings ────────────────────────────────────────────────
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# ── Built-in Farming Knowledge ────────────────────────────────
FARMING_KNOWLEDGE = """
CROP CULTIVATION GUIDE:

Rice Cultivation:
- Best season: Kharif (June-November)
- Soil: Clay or clay-loam with good water retention
- Fertilizer: NPK 120:60:60 kg/hectare
- Diseases: Blast, Brown spot, Bacterial blight
- Yield: 4-6 tonnes per hectare

Wheat Cultivation:
- Best season: Rabi (November-April)
- Soil: Well-drained loamy soil
- Fertilizer: NPK 120:60:40 kg/hectare
- Best states: Punjab, Haryana, UP, MP
- Yield: 3-5 tonnes per hectare

Cotton Cultivation:
- Best season: Kharif (April-May sowing)
- Soil: Black cotton soil (Regur)
- Fertilizer: NPK 100:50:50 kg/hectare
- Best states: Gujarat, Maharashtra, Telangana, AP

Tomato Cultivation:
- Soil: Well-drained sandy loam, pH 6.0-7.0
- Fertilizer: NPK 150:75:75 kg/hectare
- Pests: Whitefly, Aphids, Fruit borer
- Yield: 25-35 tonnes per hectare

SOIL HEALTH:

Soil Types in India:
1. Alluvial Soil: Fertile, Indo-Gangetic plains, good for wheat, rice, sugarcane
2. Black Soil: Good water retention, best for cotton, Deccan plateau
3. Red Soil: Low fertility, good for groundnut, South India
4. Laterite Soil: Acidic, good for cashew, tea, coffee
5. Sandy Soil: Poor fertility, needs heavy irrigation

Improving Soil Health:
- Add compost and Farm Yard Manure (FYM)
- Crop rotation to restore nutrients
- Use biofertilizers: Rhizobium, Azospirillum
- Test soil every 2-3 years at KVK center

IRRIGATION:

Drip Irrigation:
- Water saving: 40-60% vs flood irrigation
- Cost: Rs 60,000-1,00,000 per acre
- Subsidy: 55-90% under PMKSY scheme

Sprinkler Irrigation:
- Water saving: 30-50%
- Cost: Rs 15,000-25,000 per acre

GOVERNMENT SCHEMES:

PM-KISAN:
- Benefit: Rs 6,000 per year in 3 installments
- Eligibility: Small and marginal farmers under 2 hectares
- Apply at: pmkisan.gov.in or nearest CSC center

Fasal Bima Yojana (PMFBY):
- Crop insurance against natural disasters, pests, diseases
- Premium: 2% for Kharif, 1.5% for Rabi crops

Kisan Credit Card (KCC):
- Short term credit for farming
- Interest: 4% per year subsidized

PM Kusum Yojana:
- Solar pump for irrigation, 90% subsidy

PEST MANAGEMENT:

- Aphids: Neem oil spray 5ml per liter or imidacloprid
- Whitefly: Yellow sticky traps, imidacloprid spray
- Stem borer: Carbofuran granules, pheromone traps
- Neem oil: 5ml per liter, spray every 7-10 days

MARKET AND MSP 2024-25:
- Paddy: Rs 2,300 per quintal
- Wheat: Rs 2,275 per quintal
- Cotton: Rs 7,121 per quintal
- Maize: Rs 2,090 per quintal

SEASONS:
Kharif (June-November): Rice, maize, cotton, soybean, groundnut
Rabi (November-April): Wheat, gram, mustard, peas, barley
Zaid (March-June): Watermelon, cucumber, vegetables
"""


def create_vector_store():
    """Creates FAISS vector store from knowledge base + uploaded docs."""
    documents = [Document(page_content=FARMING_KNOWLEDGE)]

    data_folder = "data"
    if os.path.exists(data_folder):
        for filename in os.listdir(data_folder):
            filepath = os.path.join(data_folder, filename)
            try:
                if filename.endswith(".pdf"):
                    loader = PyPDFLoader(filepath)
                    documents.extend(loader.load())
                elif filename.endswith(".txt"):
                    loader = TextLoader(filepath, encoding="utf-8")
                    documents.extend(loader.load())
            except Exception as e:
                print(f"Warning: could not load {filename}: {e}")

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(documents)
    return FAISS.from_documents(chunks, embeddings)


def get_rag_chain(vector_store, language: str = "English"):
    """
    Builds RAG chain using pure LCEL — no ConversationalRetrievalChain.
    Compatible with langchain 1.2.x / langchain-core 1.2.x
    """
    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 4}
    )

    prompt = ChatPromptTemplate.from_template(
        "You are Raithu Mitra AI, an expert farming assistant for Indian farmers.\n"
        "Answer ONLY in {language}. Use simple language, emojis, and bullet points.\n"
        "Keep answers under 250 words.\n\n"
        "Context from knowledge base:\n{context}\n\n"
        "Question: {question}"
    )

    def format_docs(docs):
        return "\n\n".join(d.page_content for d in docs)

    chain = (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough(),
            "language": lambda _: language,
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    return chain


def ask_farming_question(chain, question: str, language: str = "English") -> str:
    """Ask a question to the RAG chain."""
    try:
        return chain.invoke(question)
    except Exception as e:
        return f"⚠️ Error: {str(e)}"