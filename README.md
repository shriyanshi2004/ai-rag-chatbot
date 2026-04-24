 AI Knowledge Chatbot (RAG Demo using Endee Concept)

 Overview

This project is a lightweight --AI-powered Knowledge Chatbot-- built using the concept of --Retrieval-Augmented Generation (RAG)--.

The chatbot can:

- Answer predefined quick questions
- Accept custom user queries
- Retrieve relevant information from uploaded PDF documents
- Provide fallback responses when no relevant data is found

The system demonstrates how modern AI applications use --vector search and semantic similarity-- to retrieve meaningful answers.

---

  🧠 Key Features

- ✅ --Semantic Search using Embeddings--
- ✅ --Hybrid Retrieval (Keyword + AI similarity)--
- ✅ --PDF Upload & Query Support--
- ✅ --Quick Question Buttons for Demo--
- ✅ --Fallback Response Handling--
- ✅ --Fast & Lightweight UI using Streamlit--

---

  ⚙️ Tech Stack

- --Python--
- --Streamlit-- (Frontend UI)
- --Sentence Transformers-- (Embeddings)
- --NumPy & Scikit-learn-- (Similarity Search)
- --PyPDF2-- (PDF Processing)

---

  🏗️ How It Works (RAG Concept)

1. 📄 --Data Ingestion--

   - User uploads a PDF OR uses default knowledge base
   - Text is extracted and split into smaller chunks

2. 🔢 --Embedding Generation--

   - Each chunk is converted into vector embeddings using Sentence Transformers

3. 🔍 --Query Processing--

   - User query is converted into an embedding
   - Compared with stored embeddings using cosine similarity

4. 📊 --Retrieval--

   - Top relevant chunks are selected

5. 💬 --Response--

   - Matching content is returned
   - If no match → fallback message

---

  🔍 Hybrid Search Logic

The system combines:

- --Keyword Matching-- → Handles exact word queries
- --Semantic Search-- → Handles meaning-based queries

This improves accuracy compared to using only one approach.

---

  📸 Demo Features

- 🎯 Quick Questions (one-click answers)
- 💬 Custom Query Input
- 📄 Upload PDF and ask questions from it
- ⚠️ Intelligent fallback when no data found

---

  🚀 How to Run Locally

```bash
# Clone the repository
git clone https://github.com/shriyanshi2004/endee.git

# Navigate to project folder
cd endee

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

---

  📁 Project Structure

```
project/
│── app.py
│── README.md
│── requirements.txt
```

---

  💡 Use Cases

- AI-powered document Q&A system
- Educational chatbot
- Knowledge retrieval system
- Basic RAG pipeline demonstration

---

  🔗 Endee Integration Note

This project is inspired by the concept of --vector databases like Endee--, which are used in production AI systems for:

- Semantic search
- Fast similarity retrieval
- Scalable RAG pipelines

Due to time constraints, this implementation uses an in-memory approach to simulate vector retrieval.

---

  ⚠️ Limitations

- Does not use a full LLM for answer generation
- Works best with small to medium-sized documents
- Basic chunking strategy

---

  🔮 Future Improvements

- Integrate real vector database (Endee)
- Add LLM-based answer generation (ChatGPT-style)
- Improve chunking & context handling
- Deploy as a web app

---

  🙌 Conclusion

This project demonstrates the core idea behind modern AI systems using --RAG + vector search--, and showcases how real-world AI applications retrieve and process information efficiently.

---

⭐ If you found this project useful, feel free to star the repository!
