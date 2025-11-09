# config.py - Configuration settings

import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")

# Model Configuration
MODEL_NAME = "gemini-2.0-flash"
MODEL_TEMPERATURE = 0.7

# Embedding Configuration
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Text Splitter Configuration
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# FAISS Configuration
VECTOR_STORE_PATH = "faiss_index"
ALLOW_DANGEROUS_DESERIALIZATION = True

# Similarity Search Configuration
K_DOCS = 3

# Streamlit Configuration
STREAMLIT_PAGE_TITLE = "AI PDF Chatbot"
STREAMLIT_PAGE_ICON = "📄"
STREAMLIT_LAYOUT = "wide"

# UI Configuration
PRIMARY_COLOR = "#10a37f"
SECONDARY_COLOR = "#f7f7f7"
ACCENT_COLOR = "#667eea"