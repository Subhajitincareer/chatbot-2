## Create Virtual Environment:

```bash
python -m venv myenv
myenv/scripts/activate
```

README.md - Project Documentation
📚 AI PDF Chatbot - RAG Application

A modern, full-featured Retrieval-Augmented Generation (RAG) chatbot built with Streamlit, LangChain, and Google Generative AI. Chat intelligently with your PDF documents using advanced vector embeddings and semantic search.
🌟 Features

    📄 Multiple PDF Support: Upload and process multiple PDF files simultaneously

    🤖 AI-Powered Q&A: Ask natural language questions about your documents

    🔍 Semantic Search: Uses FAISS and HuggingFace embeddings for intelligent document retrieval

    💬 ChatGPT-like UI: Modern, responsive interface similar to ChatGPT

    📊 Conversation History: Track all questions and answers

    📥 Export Conversations: Download chat history as CSV

    🔐 Secure API Integration: Google Generative AI (Gemini) powered responses

    ⚡ Fast Processing: Optimized chunking and vector search

    🎨 Beautiful Design: Gradient headers, smooth animations, and intuitive layout

🛠️ Tech Stack

    Frontend: Streamlit 1.43.2

    Backend: Python 3.8+

    LLM Framework: LangChain 1.0.5 with LCEL syntax

    Embeddings: HuggingFace Sentence Transformers (all-MiniLM-L6-v2)

    Vector DB: FAISS 1.10.0

    LLM: Google Generative AI (Gemini 2.0 Flash)

    PDF Processing: PyPDF2

    Data Processing: Pandas

📋 Prerequisites

    Python 3.8 or higher

    Google API Key (free from ai.google.dev)

    pip or conda

🚀 Installation
1. Clone the Repository

bash
git clone https://github.com/yourusername/rag_pdf_chatbot.git
cd rag_pdf_chatbot

2. Create Virtual Environment

bash
# On Windows
python -m venv myenv
myenv\\Scripts\\activate

# On macOS/Linux
python3 -m venv myenv
source myenv/bin/activate

3. Install Dependencies

bash
pip install -r requirements.txt

4. Set Up Environment Variables

bash
# Copy the example file
cp .env.example .env

# Edit .env and add your Google API key
# GOOGLE_API_KEY=your_api_key_here

5. Run the Application

bash
streamlit run app.py

The app will open in your browser at http://localhost:8501
📖 Usage Guide
1. Add API Key

    Enter your Google API Key in the settings sidebar

    Get a free key from ai.google.dev

2. Upload PDFs

    Click "Upload PDF files" in the sidebar

    Select one or multiple PDF files

    Click "Process Documents" button

    Wait for processing to complete

3. Ask Questions

    Type your question in the input field

    Click "Send" or press Enter

    Get AI-powered responses based on your documents

4. Export Conversation

    Click the "Export" button to download conversation history

    CSV file will contain all Q&A pairs with timestamps

📁 Project Structure

text
rag_pdf_chatbot/
├── app.py                      # Main Streamlit application
├── config.py                   # Configuration settings
├── requirements.txt            # Python dependencies
├── .env.example               # Environment template
├── .gitignore                 # Git ignore rules
├── README.md                  # This file
├── utils/
│   ├── pdf_processor.py       # PDF extraction and chunking
│   ├── embeddings.py          # Vector store management
│   └── chains.py              # LLM chain construction
├── data/
│   ├── faiss_index/           # Vector database (auto-generated)
│   └── conversations/         # Saved conversations
└── tests/
    └── test_app.py            # Unit tests

🔧 Configuration

Edit config.py to customize:

python
# Model Settings
MODEL_NAME = "gemini-2.0-flash"
MODEL_TEMPERATURE = 0.7

# Chunking Settings
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Search Settings
K_DOCS = 3  # Number of similar documents to retrieve

🐛 Troubleshooting
Import Error: "Cannot import name 'RecursiveCharacterTextSplitter'"

    Make sure you're using langchain_text_splitters not langchain.text_splitter

    Update LangChain: pip install --upgrade langchain

FAISS Installation Error on Windows

    Install Windows Build Tools: Download from Microsoft

    Or use pre-built wheel: pip install faiss-cpu

API Key Issues

    Verify your Google API key is valid

    Check that the key has proper permissions

    Make sure key is stored in .env file

Out of Memory Error

    Reduce CHUNK_SIZE in config.py

    Process PDFs in smaller batches

    Clear faiss_index directory and reprocess

📊 How It Works

    PDF Processing: PDFs are extracted and split into semantic chunks

    Embeddings: Each chunk is converted to embeddings using HuggingFace

    Vector Storage: Embeddings are stored in FAISS for fast retrieval

    Query Processing: User question is embedded and similar documents are found

    Response Generation: Context + Question is sent to Gemini for answer generation

    Display: Response is displayed in ChatGPT-like interface

🔐 Security

    API keys are stored locally and never shared

    Use .env file (in .gitignore) for sensitive data

    PDFs are processed locally

    No data is stored on external servers (except API calls)

🤝 Contributing

Contributions are welcome! Please:

    Fork the repository

    Create a feature branch (git checkout -b feature/AmazingFeature)

    Commit changes (git commit -m 'Add AmazingFeature')

    Push to branch (git push origin feature/AmazingFeature)

    Open a Pull Request

📄 License

This project is licensed under the MIT License - see LICENSE file for details.
👨‍💻 Author

Supratim Sen

    LinkedIn: linkedin.com/in/snsupratim

    Kaggle: kaggle.com/snsupratim

    GitHub: github.com/snsupratim

📚 Resources

    Streamlit Documentation

    LangChain Documentation

    Google Generative AI API

    FAISS Documentation

    HuggingFace Transformers

🙏 Acknowledgments

    Built with Streamlit

    Powered by Google Generative AI

    Embeddings by HuggingFace

    Vector search with FAISS

    LLM Framework LangChain

Last Updated: November 2025
Version: 2.0.0

## RAG PIPELINE USING HUGGING-FACE TRANSFORMERS:
# chatbot-2
