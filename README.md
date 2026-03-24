# Mini RAG Construction Assistant

## Demo

Below is an example of the **Mini RAG Construction Assistant** answering a question using retrieved document context.

![Chatbot Demo](demo.png)

This project implements a **Retrieval-Augmented Generation (RAG)** system for answering questions about a construction marketplace using internal documents.

The assistant retrieves relevant information from internal documents and generates grounded answers using a Large Language Model.

---

## System Architecture

The system follows a standard RAG pipeline:

Documents → Chunking → Embeddings → FAISS Vector Search → Retrieved Context → LLM Answer Generation

### Components

**Document Processing**

- Documents are loaded from `.md` files
- Text is split into overlapping chunks

**Embedding Model**

- `sentence-transformers/all-MiniLM-L6-v2`

**Vector Database**

- FAISS for semantic similarity search

**LLM**

- Local open-source model (`Llama3`) via Ollama

**Frontend**

- Streamlit chatbot interface

---

## How It Works

1. Documents are loaded and chunked.
2. Each chunk is converted into an embedding vector.
3. FAISS stores the embeddings for similarity search.
4. When a user asks a question:
   - The query is embedded
   - Similar document chunks are retrieved
5. Retrieved context is sent to the LLM.
6. The LLM generates an answer **strictly grounded in retrieved context**.

---

## Transparency

The chatbot shows:

- Final generated answer
- Source documents used
- Retrieved document chunks

This ensures the system is explainable and avoids hallucinations.

---

## Evaluation

The system was evaluated using 10 test questions derived from the internal documents.

Example queries:

- How does Indecimal ensure construction quality?
- What pricing packages are available?
- What materials are used in construction?
- How are contractor payments handled?

### Results

| Query                | Retrieval Quality | Answer Quality |
| -------------------- | ----------------- | -------------- |
| Construction quality | Correct           | Correct        |
| Pricing packages     | Correct           | Correct        |
| Materials used       | Correct           | Correct        |
| Contractor payments  | Correct           | Correct        |

The system successfully retrieved relevant document chunks and generated grounded answers.

---

## Running the Project

### Install dependencies

```bash
pip install -r requirements.txt
```

---

### 2. Install Ollama

Download and install Ollama from:

https://ollama.com

After installation, verify that Ollama is installed correctly:

```bash
ollama --version

```

---

---

### 3. Download the LLM Model

This project uses the **Llama3** open-source model through Ollama.

Run the following command to download the model:

```bash
ollama run llama3
```

The first time you run this command, Ollama will automatically download the model.

After the download finishes, you will see a prompt like:

Exit the prompt by typing:
/exit

Note: Ollama must be running for the chatbot to generate answers.

---

### 4. Run the Chatbot

Start the Streamlit application using the following command:

```bash
streamlit run app/chatbot.py
```

After running the command, Streamlit will start a local server and display a URL similar to:
http://localhost:8501

Open this link in your browser to interact with the **Mini RAG Construction Assistant**.

---

### 5. Run Evaluation (Optional)

To test the RAG system using predefined questions, run:

```bash
python evaluation/test_queries.py
```

</> Markdown
Example Output

The evaluation script prints the question, generated answer, and source documents used by the RAG system.

Example:

QUESTION: How does Indecimal ensure construction quality?

ANSWER:
Indecimal ensures construction quality through a system of 445+ quality checks across the construction lifecycle.

SOURCES:
['doc1.md', 'doc3.md']

System Architecture

The system follows a Retrieval-Augmented Generation (RAG) pipeline:
Documents
↓
Chunking
↓
Embeddings (Sentence Transformers)
↓
FAISS Vector Search
↓
Top-K Document Retrieval
↓
LLM Answer Generation (Llama3 via Ollama)
↓
Streamlit Chat Interface

Technologies Used
Python
Sentence Transformers
FAISS
Ollama (Llama3)
Streamlit

Limitations
Retrieval quality depends on chunking strategy
Small document dataset limits evaluation depth
Local LLM responses may vary slightly

Future Improvements
Hybrid search (vector + keyword search)
Cross-encoder reranking for better retrieval
Improved semantic chunking
Online deployment for public access
