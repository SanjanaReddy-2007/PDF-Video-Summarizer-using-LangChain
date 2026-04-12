# 🚀 LLM-Based Multi-Source Content Summarizer

An intelligent content processing system that extracts and summarizes unstructured data from multiple sources such as **PDF documents** and **YouTube transcripts** using **LangChain** and **Google Gemini API**.

---

## ✨ Features

* 📄 **PDF Summarization**
  Extracts and generates concise bullet-point summaries from large PDF documents

* 🎥 **YouTube Transcript Summarization**
  Converts video transcripts into structured, easy-to-read summaries

* 🧠 **LLM-Powered Processing**
  Uses Google Gemini for context-aware, high-quality summarization

* ⚡ **Prompt-Based Pipelines**
  Modular LangChain workflows for flexible and scalable text processing

---

## 🛠️ Tech Stack

* **Language:** Python
* **LLM Framework:** LangChain
* **Model:** Google Gemini (via `langchain-google-genai`)
* **Data Loaders:** PyPDFLoader, YouTubeLoader
* **Environment Management:** python-dotenv

---

## 📁 Project Structure

```
langchain-summarizer/
│── app/
│   ├── pdf_summarizer.py
│   ├── youtube_summarizer.py
│
│── .env
│── .gitignore
│── requirements.txt
│── README.md
```

---

## ⚙️ Setup & Installation

### 1. Clone the Repository

```
git clone https://github.com/your-username/langchain-summarizer.git
cd langchain-summarizer
```

### 2. Create Virtual Environment

```
python -m venv .venv
.venv\Scripts\activate   # Windows
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

### 4. Add API Key

Create a `.env` file in the root directory:

```
GOOGLE_API_KEY=your_api_key_here
```

---

## ▶️ Usage

### 📄 Run PDF Summarizer

```
python app/pdf_summarizer.py
```

### 🎥 Run YouTube Summarizer

```
python app/youtube_summarizer.py
```

---

## 🧠 How It Works

1. Loads unstructured data (PDF / YouTube transcript)
2. Processes text using LangChain document loaders
3. Applies prompt templates for structured summarization
4. Uses Gemini LLM to generate concise outputs

---

## 🚀 Future Improvements

* 🔹 Add Streamlit UI for interactive usage
* 🔹 Implement chunking for large documents
* 🔹 Store summaries in a database
* 🔹 Add keyword extraction & highlighting

---

## 🔒 Security Note

API keys are stored securely using environment variables (`.env`) and are not exposed in the codebase.

---

## 🙌 Acknowledgements

* LangChain
* Google Generative AI (Gemini)

---

## 📬 Contact

**Sanjana Reddy Are**

* 🔗 LinkedIn: https://www.linkedin.com/in/aresanjanareddy/
* 💻 GitHub: https://github.com/SanjanaReddy-2007

---

⭐ If you found this project useful, consider giving it a star!
