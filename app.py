import streamlit as st
from sentence_transformers import SentenceTransformer
import numpy as np
import PyPDF2
from sklearn.metrics.pairwise import cosine_similarity

st.title("AI Knowledge Chatbot - RAG Demo 🚀")

# ---------- LOAD MODEL ----------
@st.cache_resource
def load_model():
    return SentenceTransformer('all-MiniLM-L6-v2')

model = load_model()

# ---------- INIT SESSION ----------
if "documents" not in st.session_state:
    st.session_state.documents = [
        "AI is the simulation of human intelligence.",
        "Machine learning is a subset of AI.",
        "Python is widely used in AI.",
        "RAG combines retrieval and generation.",
        "Vector databases store embeddings.",
        "Endee is a vector database for AI applications."
    ]

if "pdf_uploaded" not in st.session_state:
    st.session_state.pdf_uploaded = False

# ---------- PDF PROCESSING ----------
def extract_text(pdf_file):
    text = ""
    reader = PyPDF2.PdfReader(pdf_file)
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text

def split_text(text, chunk_size=100):
    words = text.split()
    chunks = []
    for i in range(0, min(len(words), 2000), chunk_size):
        chunks.append(" ".join(words[i:i+chunk_size]))
    return chunks

# Upload PDF
uploaded_file = st.file_uploader("Upload PDF (optional)", type=["pdf"])

if uploaded_file and not st.session_state.pdf_uploaded:
    text = extract_text(uploaded_file)
    pdf_chunks = split_text(text)

    # Add PDF data once
    st.session_state.documents.extend(pdf_chunks)
    st.session_state.pdf_uploaded = True

    st.success("PDF processed successfully!")

# ---------- EMBEDDINGS ----------
@st.cache_data
def get_embeddings(docs):
    return model.encode(docs)

doc_embeddings = get_embeddings(tuple(st.session_state.documents))

# ---------- ANSWER FUNCTION ----------
def get_answer(query):
    query_lower = query.lower()

    # Keyword match (for exact queries like "AI", "OS")
    keyword_matches = [
        doc for doc in st.session_state.documents 
        if query_lower in doc.lower()
    ]

    if keyword_matches:
        return " ".join(keyword_matches[:2])

    # Semantic search
    query_embedding = model.encode([query])
    scores = cosine_similarity(doc_embeddings, query_embedding)

    best_score = np.max(scores)

    if best_score < 0.5:
        return "No relevant data found right now. Will get back to you ASAP."

    top_indices = scores.flatten().argsort()[-3:][::-1]

    response = ""
    for i in top_indices:
        response += st.session_state.documents[i] + " "

    return response.strip()

# ---------- QUICK QUESTIONS ----------
st.subheader("Quick Questions (Click to get instant answers)")

quick_questions = [
    "What is AI?",
    "What is Machine Learning?",
    "What is RAG?",
    "What is Endee?"
]

for q in quick_questions:
    if st.button(q):
        st.write("### Answer:")
        st.write(get_answer(q))

# ---------- QUERY ----------
st.subheader("Ask your query")

query = st.text_input("Enter your question...")

if query:
    with st.spinner("Finding best answer..."):
        st.write("### Answer:")
        st.write(get_answer(query))