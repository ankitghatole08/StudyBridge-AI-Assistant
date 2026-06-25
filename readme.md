# 🎓 StudyBridge Assistant

AI-Powered University Information Assistant for TH Bingen University of Applied Sciences

---

## 📌 Overview

StudyBridge Assistant is a Retrieval-Augmented Generation (RAG) chatbot designed to help prospective and current students quickly access information about TH Bingen University.

The assistant combines:

* Local LLMs using Ollama
* Chroma Vector Database
* LangChain RAG Pipeline
* Streamlit Frontend
* Structured Program Catalog

to answer questions related to:

* Master's Programs
* English-Taught Programs
* Admissions
* Student Visa
* Accommodation
* University Regulations
* Academic Information

The entire system runs locally and is optimized for low-resource hardware.

---
## 📸 Application Screenshots

### 🏠 StudyBridge Assistant Home Screen

This is the main interface of the StudyBridge Assistant where users can ask questions about TH Bingen University, explore programs, admissions, visa information, and accommodation details.

![StudyBridge Assistant](screenshots/study.png)

---

### ⏳ Document Retrieval and Processing

The assistant retrieves relevant university documents, searches the vector database, and generates responses using the local Ollama LLM.

![Loading State](screenshots/searching.png)

---

### 🏠 Dormitory Information Example

Example interaction showing how the assistant answers accommodation-related questions using information retrieved from university documents.

![Dormitory Query Example](screenshots/dorm.png)

---

### Data Indexing Pipeline

```text
PDF Documents
      │
      ▼
Document Loader
      │
      ▼
Text Chunking
      │
      ▼
Embedding Model
      │
      ▼
Chroma Vector Database
```

### Runtime Query Flow

```text
User Question
      │
      ▼
Intent Classifier
      │
      ├────────────► Catalog Route
      │                    │
      │                    ▼
      │              Program Catalog
      │                    │
      │                    ▼
      │               Final Answer
      │
      ▼
RAG Route
      │
      ▼
Vector Search
      │
      ▼
Retrieved Context
      │
      ▼
Prompt Builder
      │
      ▼
Ollama LLM
      │
      ▼
Final Answer
```

---

## 🛠️ Tech Stack

| Component      | Technology            |
| -------------- | --------------------- |
| Frontend       | Streamlit             |
| LLM            | Ollama                |
| Embeddings     | Sentence Transformers |
| Framework      | LangChain             |
| Vector Store   | ChromaDB              |
| PDF Processing | PyMuPDF               |
| Language       | Python                |

---

## 📂 Project Structure

```text
StudyBridge/
│
├── app.py
│
├── data/
│   ├── pdfs/
│   └── website_data_en.json
│
├── generated_data/
│   ├── chat_history.json
│   ├── program_catalog.json
│   └── special_programs.json
│
├── chroma_db/
│
├── pages/
│   └── 1_Analytics.py
│
├── scripts/
│   ├── build_index.py
│   ├── build_catalog.py
│   └── inspect_docs.py
│
├── src/
│   ├── catalog.py
│   ├── intent.py
│   ├── llm.py
│   ├── loader.py
│   ├── memory.py
│   ├── prompts.py
│   ├── rag.py
│   ├── utils.py
│   └── vectorstore.py
│
├── architecture.png
│  
│
├── requirements.txt
│
└── README.md
```

---

## 🚀 Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/studybridge-assistant.git

cd studybridge-assistant
```

### 2. Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🤖 Ollama Setup

Install Ollama:

https://ollama.com

Pull the model:

```bash
ollama pull llama3.2:3b
```

Start Ollama:

```bash
ollama serve
```

---

## 🧱 Build Vector Database

```bash
python scripts/build_index.py
```

Expected output:

```text
Vector DB created successfully
```

---

## ▶️ Run Application

```bash
streamlit run app.py
```

Application opens at:

```text
http://localhost:8501
```

---

## 📈 Future Improvements

Possible future enhancements:

* Multi-university support
* Admin dashboard
* User authentication
* Docker deployment
* Evaluation metrics
* Conversation memory improvements
* Better intent classification

---

```
