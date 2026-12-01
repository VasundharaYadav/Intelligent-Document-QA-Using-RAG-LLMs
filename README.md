
# Intelligent Document Question Answering System using RAG & LLMs

An AI-powered **Intelligent Document Question Answering System** developed using Retrieval Augmented Generation (RAG), Large Language Models (LLMs), Semantic Search, and Vector Databases.

The application enables users to upload PDF documents, ask questions in natural language, retrieve relevant information using semantic similarity search, and generate context-aware answers using Llama 3.2 1B through Ollama.

---

## 1. Project Overview

The Intelligent Document Question Answering System is a Generative AI application designed to simplify information retrieval from PDF documents.

The system extracts text from uploaded PDF files, divides the extracted content into smaller overlapping chunks, generates numerical embeddings using Sentence Transformers, and stores these embeddings in a FAISS vector database.

When a user asks a question, the application converts the question into an embedding, retrieves the top 3 relevant document chunks using FAISS, and provides the retrieved context to a locally running Llama 3.2 1B model through Ollama.

The generated answer is displayed through an interactive Streamlit web interface.

## 2. Problem Statement

Reading and searching through lengthy PDF documents manually can be time-consuming and inefficient.

Traditional keyword-based search approaches may also fail to understand the contextual meaning of user questions.

This project addresses these challenges by combining semantic search with Large Language Models using Retrieval Augmented Generation.

Users can interact with their PDF documents through natural language questions and receive relevant, context-aware answers.

## 3. Project Objectives

- Develop an interactive PDF-based Question Answering System.
- Extract readable text from uploaded PDF documents.
- Divide large documents into smaller overlapping chunks.
- Generate semantic embeddings using Sentence Transformers.
- Store document embeddings using FAISS.
- Retrieve relevant information through semantic similarity search.
- Integrate Llama 3.2 1B using Ollama.
- Generate context-aware answers using retrieved document content.
- Develop an interactive interface using Streamlit.

## 4. Key Features

- **PDF Document Upload:** Upload PDF documents through the Streamlit interface.
- **Text Extraction:** Extract readable content from PDF pages using PyPDF2.
- **Text Chunking:** Divide extracted text into smaller overlapping chunks.
- **Embedding Generation:** Generate numerical vector representations using Sentence Transformers.
- **Vector Database:** Store embeddings using FAISS.
- **Semantic Search:** Retrieve relevant document chunks based on the meaning of user questions.
- **RAG Architecture:** Combine document retrieval with LLM-based answer generation.
- **Local LLM Integration:** Execute Llama 3.2 1B locally using Ollama.
- **Context-Aware Responses:** Generate answers using retrieved document context.
- **Interactive Interface:** Explore the application using Streamlit.
- **Project Flow:** Understand the complete RAG architecture.
- **Technical Concepts:** Learn about embeddings, vector databases, semantic search, RAG and LLMs.

## 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| PyPDF2 | PDF text extraction |
| Sentence Transformers | Text embedding generation |
| all-MiniLM-L6-v2 | Pre-trained embedding model |
| FAISS | Vector database and similarity search |
| NumPy | Numerical operations and embedding conversion |
| Requests | HTTP communication with Ollama |
| Ollama | Local LLM execution environment |
| Llama 3.2 1B | Context-aware answer generation |

## 6. System Architecture

The project follows a Retrieval Augmented Generation architecture consisting of document processing, embedding generation, semantic retrieval, and LLM-based response generation.

### Complete RAG Workflow

```text
                PDF DOCUMENT UPLOAD
                         |
                         v
                PDF TEXT EXTRACTION
                     (PyPDF2)
                         |
                         v
                   TEXT CHUNKING
                (500 Characters)
                (100 Characters Overlap)
                         |
                         v
               EMBEDDING GENERATION
              (Sentence Transformers)
                         |
                         v
                 VECTOR CONVERSION
                      (NumPy)
                         |
                         v
                FAISS VECTOR DATABASE
                         |
                         |
                USER ASKS QUESTION
                         |
                         v
                QUESTION EMBEDDING
              (Sentence Transformers)
                         |
                         v
                   SEMANTIC SEARCH
                       (FAISS)
                         |
                         v
                RETRIEVE TOP 3 CHUNKS
                         |
                         v
               PREPARE RETRIEVED CONTEXT
                         |
                         v
                CONTEXT + USER QUESTION
                         |
                         v
                 PROMPT ENGINEERING
                         |
                         v
                  OLLAMA LOCAL API
                         |
                         v
                   LLAMA 3.2 1B
                         |
                         v
                   FINAL AI ANSWER
                         |
                         v
                 STREAMLIT INTERFACE
```

## 7. How the Application Works

**Step 1: PDF Document Upload**

Users upload a PDF document through the Streamlit file uploader.

**Step 2: PDF Text Extraction**

PyPDF2 reads the uploaded PDF and extracts readable text from its pages.

**Step 3: Text Chunking**

The extracted text is divided into smaller overlapping chunks.

Current configuration:

- Chunk Size: 500 characters.
- Chunk Overlap: 100 characters.

Overlapping chunks help maintain contextual continuity between consecutive text segments.

**Step 4: Embedding Generation**

Sentence Transformers uses the `all-MiniLM-L6-v2` model to convert document chunks into numerical vector representations called embeddings.

**Step 5: FAISS Vector Database**

NumPy converts the generated embeddings into Float32 arrays, which are stored in a FAISS `IndexFlatL2` index.

**Step 6: User Question Processing**

The user enters a natural language question through the Streamlit interface. The question is converted into an embedding using the same Sentence Transformer model.

**Step 7: Semantic Search**

FAISS performs similarity searching using L2 distance and retrieves the top 3 matching document chunks.

**Step 8: Context Preparation**

The retrieved chunks are combined into a context string and passed to the LLM.

Users can also view the retrieved context through an expandable section.

**Step 9: LLM Integration**

The retrieved context and user question are combined into a structured prompt and sent to the locally running Llama 3.2 1B model through the Ollama HTTP API.

**Step 10: Answer Generation**

Llama 3.2 1B generates a context-aware response using the retrieved document information.

The prompt instructs the model to respond using the provided context and indicate when the answer cannot be found in the uploaded PDF.

**Step 11: Result Display**

The generated answer is displayed through the Streamlit web application.

---

# 8. Installation and Setup Guide

Follow the steps below to configure and execute the project on your local machine.

### Complete Project Structure

```text
    Intelligent-Document-QA-Using-RAG-LLMs/
    │
    ├── Intelligent_Document_Question_Answering_System_using_RAG_and_LLM.py
    ├── requirements.txt
    ├── README.md
    └── .gitignore
```
### Prerequisites

Before starting, ensure that you have:

- Python installed.
- Git installed.
- Internet connectivity for downloading Python libraries and LLM models.
- Sufficient disk space for downloading the embedding model and Llama 3.2 1B.
- Ollama installed on your system.


### Step 1: Clone the GitHub Repository

Open your terminal or PowerShell and execute:

```powershell
git clone https://github.com/SurajGardi/Intelligent-Document-QA-Using-RAG-LLMs.git
```

Navigate to the project directory:

```powershell
cd Intelligent-Document-QA-Using-RAG-LLMs
```

### Step 2: Create and Activate a Python Virtual Environment

Create a virtual environment:

```powershell
python -m venv venv
```

Activate the virtual environment.

**Windows Command Prompt:**

```cmd
venv\Scripts\activate
```

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

After successful activation, your terminal should display:

```text
(venv)
```

**Note:** If you already have the `venv_LLM` virtual environment configured, you can reuse it instead of creating another environment.

For Windows PowerShell:

```powershell
.\venv_LLM\Scripts\Activate.ps1
```

### Step 3: Update pip

Execute the following command inside your activated virtual environment:

```powershell
python -m pip install --upgrade pip
```

This updates the Python package installer.

### Step 4: Install Required Python Libraries

Install the dependencies required by the RAG application:

```powershell
python -m pip install -r requirements.txt
```

The project uses the following libraries:

| Library | Purpose |
|---|---|
| Streamlit | Web application development |
| PyPDF2 | PDF text extraction |
| faiss-cpu | Vector indexing and similarity search |
| NumPy | Numerical operations |
| Requests | Communication with Ollama |
| Sentence Transformers | Embedding generation |

**Important:** The Sentence Transformers library also installs its required model dependencies, including PyTorch.

### Step 5: Install the Ollama Application

Ollama allows users to download and execute supported Large Language Models locally.

Official Download Link:

https://ollama.com/download

Download and install Ollama according to your operating system.

After installation, open a new terminal and verify the installation:

```powershell
ollama --version
```

The installed Ollama version should be displayed.

**Important:** Installing Python libraries and installing the Ollama application are two different things. The Ollama application must be installed separately to execute local language models.

### Step 6: Download the Llama 3.2 1B Model

This project uses the Llama 3.2 1B pretrained language model.

Execute the following command:

```powershell
ollama pull llama3.2:1b
```

This downloads the Llama 3.2 1B model to your local machine.

After downloading, verify the available models:

```powershell
ollama list
```

The downloaded model should appear in the list.

### Step 7: Test the Llama 3.2 1B Model

Execute:

```powershell
ollama run llama3.2:1b
```

Enter a sample prompt:

```text
Explain Python in simple terms.
```

The model should generate a response.

To exit the interactive session:

```text
/bye
```

**Note:** The model download requires an internet connection and sufficient disk space. Once downloaded, the model can run locally without downloading it again.

### Step 8: Verify Ollama Using Python

Ensure that Ollama is installed and running.

Your project communicates with Ollama using its HTTP API.

The application uses the following endpoint:

```text
http://localhost:11434/api/generate
```

You can verify the connection by executing this sample Python program:

```python
import requests

url = "http://localhost:11434/api/generate"

payload = {
    "model": "llama3.2:1b",
    "prompt": "Explain Artificial Intelligence.",
    "stream": False
}

response = requests.post(url, json=payload)

response.raise_for_status()

result = response.json()

print(result["response"])
```

If the program displays a generated response, Ollama is communicating successfully with Python.

### Step 9: Run the Streamlit Application

After installing all dependencies and downloading the LLM model, execute:

```powershell
streamlit run app.py
```

If you retain the original Python filename instead of renaming it to `app.py`, use:

```powershell
streamlit run Intelligent_Document_Question_Answering_System_using_RAG_and_LLM.py
```

The application will open in your default web browser.

Default local address:

```text
http://localhost:8501
```

### Step 10: Use the Application

1. Open the Streamlit application.
2. Navigate to the **Upload PDF** tab.
3. Upload a PDF document.
4. Wait for PDF text extraction.
5. Allow the application to generate embeddings and create the FAISS vector database.
6. Enter a question related to the uploaded document.
7. View the retrieved relevant context.
8. Read the AI-generated answer.

---

# 9. Additional LLM Practical Environment Setup

This section contains additional setup instructions for beginners who also want to explore the internal working of Large Language Models.

These instructions follow the LLM practical setup.

**Note:** This is an additional learning environment. The GPT-2 and DistilGPT2 demonstrations below are not required to run the RAG application.

### Step 1: Activate the Existing Virtual Environment

The existing Python virtual environment is named:

```text
venv_LLM
```

There is no need to create another environment if it already exists.

**Windows Command Prompt:**

```cmd
venv_LLM\Scripts\activate
```

**Windows PowerShell:**

```powershell
.\venv_LLM\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source venv_LLM/bin/activate
```

After successful activation, the terminal should display:

```text
(venv_LLM)
```

### Step 2: Update pip

```powershell
python -m pip install --upgrade pip
```

### Step 3: Install Required LLM Libraries

Execute:

```powershell
python -m pip install numpy torch transformers ollama
```

The following libraries will be used during LLM practical sessions.

| Library | Purpose |
|---|---|
| NumPy | Numerical operations, arrays and mathematical calculations |
| PyTorch | Tensor operations, neural networks and embeddings |
| Transformers | Loading pretrained language models, tokenizers and text-generation pipelines |
| Ollama | Connecting Python applications with locally running language models |

**Official References:**

- NumPy: https://numpy.org/
- PyTorch: https://pytorch.org/get-started/locally/
- Hugging Face Transformers: https://huggingface.co/docs/transformers/
- Ollama Python Library: https://github.com/ollama/ollama-python

**Note:** The command above installs the standard PyTorch package. Users with special GPU configurations should refer to the official PyTorch installation instructions.

### Step 4: Install Ollama

Download and install Ollama:

https://ollama.com/download

Verify the installation:

```powershell
ollama --version
```

### Step 5: Download the LLM Model

Download Llama 3.2 1B:

```powershell
ollama pull llama3.2:1b
```

Verify available models:

```powershell
ollama list
```

Execute the model:

```powershell
ollama run llama3.2:1b
```

### Step 6: Download Hugging Face Models

The following pretrained models are used for understanding LLM concepts.

**1. GPT-2**

Used for:
- Tokenization.
- Token IDs.

Model Reference:

https://huggingface.co/openai-community/gpt2

**2. DistilGPT2**

Used for:
- Token embeddings.
- Next-token prediction.
- Text generation.

Model Reference:

https://huggingface.co/distilbert/distilgpt2

These models are downloaded automatically when first loaded through the Transformers library.

To download and cache the models in advance, execute:

```python
from transformers import AutoTokenizer
from transformers import AutoModelForCausalLM

# Download GPT-2 tokenizer
AutoTokenizer.from_pretrained("gpt2")

# Download DistilGPT2 tokenizer and model
AutoTokenizer.from_pretrained("distilgpt2")

AutoModelForCausalLM.from_pretrained("distilgpt2")

print("Models downloaded successfully")
```

Wait until the downloads are completed.

### Step 7: Verify Python Libraries

Execute:

```python
import numpy
import torch
import transformers
import ollama

print("NumPy:", numpy.__version__)
print("PyTorch:", torch.__version__)
print("Transformers:", transformers.__version__)

print("All required libraries imported successfully")
```

If the program executes without errors, the Python libraries have been installed successfully.

### Step 8: Verify Ollama Using Python Library

Ensure that the Ollama application or server is running.

Execute:

```python
from ollama import chat

response = chat(
    model="llama3.2:1b",
    messages=[
        {
            "role": "user",
            "content": "Hello, explain Artificial Intelligence."
        }
    ]
)

print(response.message.content)
```

The program should display a generated response from the locally running language model.

---

# 10. Application Interface

The Streamlit application provides three main sections.

### 1. Upload PDF

- Upload PDF documents.
- View extracted text.
- View document processing metrics.
- Generate embeddings.
- Create a FAISS vector database.
- Ask questions related to the uploaded document.
- View retrieved relevant context.
- Display AI-generated answers.

### 2. Project Flow

Displays the complete RAG architecture and processing workflow, from PDF upload to final answer generation.

### 3. Technical Concepts

Provides explanations of the major technologies and concepts used in the application:

- PDF Processing
- Text Chunking
- Embeddings
- Sentence Transformers
- Vector Databases
- FAISS
- Semantic Search
- Retrieval Augmented Generation
- Large Language Models
- Prompt Engineering
- Ollama
- Llama 3.2 1B

---

# 11. Project Configuration

| Parameter | Configuration |
|---|---|
| Embedding Model | all-MiniLM-L6-v2 |
| Chunk Size | 500 Characters |
| Chunk Overlap | 100 Characters |
| Vector Database | FAISS |
| FAISS Index | IndexFlatL2 |
| Retrieval Count | Top 3 Chunks |
| LLM Runtime | Ollama |
| Language Model | llama3.2:1b |
| Ollama API | http://localhost:11434/api/generate |
| Web Framework | Streamlit |

---

# 12. Important Notes and Limitations

- The application currently supports PDF document uploads.
- Uploaded PDFs should contain extractable text. Scanned documents requiring OCR are not supported by the current implementation.
- The FAISS vector index is created during document processing and is not configured for persistent storage.
- The embedding model is cached using Streamlit's `st.cache_resource`.
- Ollama must be installed and running locally before generating answers.
- The Llama 3.2 1B model must be downloaded through Ollama.
- The application retrieves the top 3 matching chunks for each question.
- Answer quality depends on document text extraction, retrieval relevance, and LLM generation.
- The application currently processes the uploaded document within its active Streamlit execution workflow.

# 13. Learning Outcomes

Through this project, the following concepts and practical skills are demonstrated:

- Understanding Generative AI and Large Language Models.
- Implementing Retrieval Augmented Generation architecture.
- Working with Transformer-based embedding models.
- Understanding tokenization and token IDs.
- Understanding embeddings and vector representations.
- Performing semantic similarity searches.
- Working with vector databases using FAISS.
- Integrating locally hosted LLMs using Ollama.
- Understanding prompt engineering techniques.
- Building interactive AI applications using Streamlit.
- Developing end-to-end Python-based Generative AI applications.

# 14. Future Enhancements

Potential improvements for future versions include:

- Support for multiple PDF documents.
- Persistent FAISS vector database storage.
- Conversation history and multi-turn question answering.
- Source document and page-level citations.
- OCR support for scanned PDF documents.
- Advanced text chunking strategies.
- Improved retrieval techniques and relevance filtering.
- Downloadable question-answering reports.

# 15. Author

**Vasundhara Rahul Yadav**

GitHub: https://github.com/VasundharaYadav

Project Repository:

https://github.com/VasundharaYadav/Intelligent-Document-QA-Using-RAG-LLMs

---

⭐ If you find this project useful, consider giving the repository a star!
