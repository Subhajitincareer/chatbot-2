QUICK_START.md - Quick Setup Guide
🚀 Quick Start Guide - 5 Minutes Setup
Step 1: Install Python Requirements (1 minute)

bash
# Create virtual environment
python -m venv myenv

# Activate it
# On Windows:
myenv\Scripts\activate
# On Mac/Linux:
source myenv/bin/activate

# Install packages
pip install -r requirements.txt

Step 2: Get Google API Key (2 minutes)

    Visit https://ai.google.dev/

    Click "Get API Key"

    Create a new key in Google Cloud Console

    Copy the key

Step 3: Configure Environment (1 minute)

bash
# Copy example file
cp .env.example .env

# Edit .env and paste your API key
# Open .env file and set:
# GOOGLE_API_KEY=your_copied_key_here

Step 4: Run Application (1 minute)

bash
streamlit run app.py init.py

The app will open at http://localhost:8501
📖 First Time Usage

    Enter API Key: Paste your Google API Key in the sidebar

    Upload PDF: Click "Upload PDF files" and select your documents

    Process: Click "Process Documents" button

    Ask: Type your question and click Send

    Export: Download your chat history anytime

🔧 Project Files Explained
File	Purpose
app.py	Main Streamlit application with UI
config.py	Configuration settings
pdf_processor.py	PDF extraction utilities
embeddings.py	Vector store management
chains.py	LangChain QA chain
requirements.txt	Python dependencies
.env	API keys (create from .env.example)
⚡ Common Commands

bash
# Run the app
streamlit run app.py

# Install specific package
pip install package_name

# Update requirements
pip freeze > requirements.txt

# Clear cache
streamlit cache clear

# Run with specific port
streamlit run app.py --server.port 8502

🆘 Common Issues & Fixes
Issue: "ModuleNotFoundError"

bash
# Solution: Reinstall requirements
pip install -r requirements.txt --upgrade

Issue: API Key Error

bash
# Make sure .env file has:
GOOGLE_API_KEY=your_actual_key
# (not the placeholder)

Issue: FAISS Installation Error (Windows)

bash
# Solution:
pip install faiss-cpu==1.10.0

Issue: Out of Memory

    Reduce CHUNK_SIZE in config.py from 1000 to 500

    Process smaller PDFs

    Clear faiss_index directory

📊 Example Questions to Try

Once you upload a PDF, try asking:

    "What is the main topic of this document?"

    "Summarize the key points"

    "What are the conclusions?"

    "Explain the methodology"

    "Who are the authors?"

🎯 Next Steps

    Customize UI: Edit CSS in app.py

    Add More Models: Extend chains.py with new LLMs

    Database Integration: Add conversation history to database

    Deploy: Use Streamlit Cloud or Docker

    Add Features: Implement document summarization, etc.

📚 Resources

    Streamlit: https://docs.streamlit.io/

    LangChain: https://python.langchain.com/

    Google AI: https://ai.google.dev/

    FAISS: https://github.com/facebookresearch/faiss

💡 Pro Tips

    Use .env file to manage API keys securely

    Process documents once and reuse the vector store

    Adjust temperature in config.py for different response styles

    Experiment with different chunk sizes for better results

    Export conversations regularly for backup

Questions? Check README.md for detailed documentation or open an issue on GitHub.