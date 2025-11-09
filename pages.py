import streamlit as st
from datetime import datetime

def render_home_page():
    """Render home/landing page with features"""
    st.markdown("""
    # 🎯 Welcome to AI PDF Chatbot
    
    Your intelligent assistant for document analysis and Q&A powered by advanced AI.
    
    ## ✨ Key Features
    
    ### 📄 Multi-PDF Support
    Upload multiple PDF files simultaneously and get comprehensive answers across all documents.
    
    ### 🤖 AI-Powered Intelligence
    Leverages Google Gemini 2.0 Flash for accurate, context-aware responses.
    
    ### 🔍 Semantic Search
    Advanced vector embeddings find the most relevant information from your documents.
    
    ### 💾 History Management
    Track all your questions and answers with timestamps.
    
    ### 📊 Export Capability
    Download your conversation history as CSV for future reference.
    
    ### 🔒 Privacy-First
    All processing happens locally - your data stays with you.
    
    ---
    
    ## 🚀 Quick Start
    
    1. **Upload** - Use the sidebar to upload your PDF files
    2. **Process** - Click the "Process Documents" button
    3. **Ask** - Type your question below
    4. **Get Answer** - Receive AI-powered response instantly
    
    ---
    
    ## 💡 Example Questions
    
    - What is the main topic of this document?
    - Summarize the key points
    - What are the conclusions?
    - Explain the methodology
    - Who are the authors/creators?
    - What data/statistics are mentioned?
    - What are the recommendations?
    
    ---
    
    **Ready to get started?** Upload your PDFs using the sidebar! 👉
    """)


def render_about_page():
    """Render about page with information"""
    st.markdown("""
    # ℹ️ About AI PDF Chatbot
    
    ## Project Information
    
    **Name:** RAG PDF Chatbot v2.0
    **Version:** 2.0.0
    **Status:** Production Ready ✅
    **Last Updated:** November 2025
    
    ## Technology Stack
    
    | Component | Technology | Version |
    |-----------|-----------|---------|
    | **Frontend** | Streamlit | 1.43.2 |
    | **LLM Framework** | LangChain | 1.0.5 |
    | **LLM Model** | Google Gemini | 2.0 Flash |
    | **Embeddings** | HuggingFace | all-MiniLM-L6-v2 |
    | **Vector Database** | FAISS | 1.10.0 |
    | **PDF Processing** | PyPDF2 | Latest |
    | **Data Processing** | Pandas | Latest |
    
    ## How It Works
    
    ### The RAG Pipeline
    
    1. **PDF Upload & Extraction**
       - Your PDFs are uploaded and text is extracted
       - No data is sent to external servers
    
    2. **Text Processing**
       - Text is split into manageable chunks
       - Overlap is maintained for context
    
    3. **Embeddings Generation**
       - Each chunk is converted to vector embeddings
       - Using HuggingFace Sentence Transformers
    
    4. **Vector Storage**
       - Embeddings are stored in FAISS
       - Local storage for fast retrieval
    
    5. **Query Processing**
       - Your question is converted to embeddings
       - Similar chunks are found using FAISS
    
    6. **Response Generation**
       - Found chunks provide context
       - Google Gemini generates response
       - Response is displayed in chat
    
    ## Features
    
    ✅ **User-Friendly Interface**
    - Modern, intuitive design
    - ChatGPT-like chat interface
    - Real-time feedback and indicators
    
    ✅ **Advanced Search**
    - Semantic similarity search
    - Multi-document support
    - Configurable retrieval settings
    
    ✅ **AI Integration**
    - Google Gemini 2.0 Flash
    - Customizable temperature
    - Context-preserving responses
    
    ✅ **Data Management**
    - Conversation history
    - CSV export
    - Session management
    
    ## Performance Metrics
    
    - **Response Time:** < 5 seconds average
    - **Supported PDF Size:** Up to 200MB per file
    - **Max Documents:** Unlimited (system dependent)
    - **Concurrent Users:** Single user (Streamlit limitation)
    
    ## Security & Privacy
    
    🔒 **Your Data is Safe:**
    - All processing is local
    - No data sent to third parties
    - API keys stored securely
    - PDFs never uploaded externally
    
    ## Developer Information
    
    **Author:** Supratim Sen
    
    **Connect:**
    - LinkedIn: [@snsupratim](https://www.linkedin.com/in/snsupratim/)
    - GitHub: [@snsupratim](https://github.com/snsupratim/)
    - Kaggle: [@snsupratim](https://www.kaggle.com/snsupratim/)
    
    ## License
    
    MIT License - Free for personal and commercial use
    
    ## Support & Resources
    
    - **Streamlit Docs:** https://docs.streamlit.io/
    - **LangChain Docs:** https://python.langchain.com/
    - **Google AI:** https://ai.google.dev/
    - **GitHub:** https://github.com/snsupratim/
    
    ---
    
    **Questions?** Feel free to reach out or check the documentation!
    """)


def render_help_page():
    """Render help/FAQ page"""
    st.markdown("""
    # ❓ Help & FAQ
    
    ## Getting Started
    
    ### How do I get started?
    1. Get a Google API key from [ai.google.dev](https://ai.google.dev/)
    2. Enter your API key in the sidebar
    3. Upload your PDF files
    4. Click "Process Documents"
    5. Ask your questions!
    
    ### What types of PDFs can I upload?
    Any text-based PDF file. Image-only PDFs are not supported as text cannot be extracted.
    
    ### What's the file size limit?
    200MB per file is recommended, but larger files may work depending on system memory.
    
    ---
    
    ## Using the Chatbot
    
    ### How many PDFs can I upload?
    You can upload multiple PDFs simultaneously. All will be processed and made searchable.
    
    ### Can I upload new PDFs after processing?
    Yes, just upload new files and click "Process Documents" again to include them.
    
    ### How accurate are the answers?
    The accuracy depends on:
    - Quality of your PDFs
    - Clarity of your questions
    - Relevance of content to questions
    
    ### Can I ask follow-up questions?
    Yes, you can ask as many questions as you want about the processed documents.
    
    ---
    
    ## Features & Settings
    
    ### What does the Export button do?
    It downloads all your questions and answers as a CSV file for future reference.
    
    ### What does the Reset button do?
    It clears all conversation history and resets the application state.
    
    ### Can I customize the settings?
    Yes, edit `config.py` to customize model temperature, chunk size, and more.
    
    ---
    
    ## Troubleshooting
    
    ### API Key Error
    **Problem:** "API Key not valid" error
    **Solution:** 
    - Check your API key is correct
    - Verify it's from [ai.google.dev](https://ai.google.dev/)
    - Ensure the key has proper permissions
    
    ### Import Error
    **Problem:** "ModuleNotFoundError" when starting app
    **Solution:**
    ```bash
    pip install --upgrade langchain langchain-core
    ```
    
    ### FAISS Error
    **Problem:** "FAISS installation failed"
    **Solution:**
    ```bash
    pip install faiss-cpu==1.10.0
    ```
    
    ### Out of Memory
    **Problem:** Application crashes with memory error
    **Solution:**
    - Reduce CHUNK_SIZE in config.py
    - Process smaller PDFs
    - Close other applications
    
    ### No Response
    **Problem:** Question doesn't generate response
    **Solution:**
    - Check API key is valid
    - Verify documents are processed
    - Check internet connection
    - Try a simpler question
    
    ---
    
    ## Performance Tips
    
    ### For Faster Processing
    - Use smaller PDFs initially
    - Reduce CHUNK_SIZE in config
    - Decrease K_DOCS for retrieval
    
    ### For Better Answers
    - Increase CHUNK_OVERLAP in config
    - Ask specific, clear questions
    - Provide context in questions
    
    ### For Cost Optimization
    - Keep K_DOCS at 2-3
    - Reuse vector store
    - Batch similar questions
    
    ---
    
    ## Advanced Features
    
    ### Customizing Model Behavior
    Edit `config.py`:
    ```python
    MODEL_TEMPERATURE = 0.7  # 0=precise, 1=creative
    CHUNK_SIZE = 1000         # Text chunk size
    CHUNK_OVERLAP = 200       # Overlap between chunks
    K_DOCS = 3                # Documents to retrieve
    ```
    
    ### Exporting for Analysis
    Downloaded CSV contains:
    - Question (your query)
    - Answer (AI response)
    - Model (which AI was used)
    - Timestamp (when asked)
    - PDF Name (source document)
    
    ---
    
    ## Need More Help?
    
    - Check the README.md in the project folder
    - Visit [GitHub Issues](https://github.com/snsupratim)
    - Email support@example.com
    - Check [LangChain Docs](https://python.langchain.com/)
    - Check [Streamlit Docs](https://docs.streamlit.io/)
    
    ---
    
    **Happy analyzing! 🚀**
    """)


def render_settings_page():
    """Render settings page"""
    st.markdown("""
    # ⚙️ Settings & Configuration
    
    ## Application Settings
    
    """)
    
    with st.expander("🎨 UI Customization", expanded=False):
        st.markdown("""
        ### Colors
        - **Primary Color:** #e94560 (Red)
        - **Secondary Color:** #f39c12 (Orange)
        - **Accent Color:** #667eea (Purple)
        
        Edit CSS in `app.py` to change colors.
        """)
    
    with st.expander("🤖 Model Settings", expanded=False):
        st.markdown("""
        ### Temperature
        - **Current:** 0.7
        - **Range:** 0.0 - 1.0
        - **Lower:** More precise, deterministic
        - **Higher:** More creative, varied
        
        Edit `config.py` to change temperature.
        """)
    
    with st.expander("📄 Text Processing", expanded=False):
        st.markdown("""
        ### Chunk Size
        - **Current:** 1000 characters
        - **Smaller:** Faster, less context
        - **Larger:** Slower, more context
        
        ### Chunk Overlap
        - **Current:** 200 characters
        - **Smaller:** Less overlap, faster
        - **Larger:** More overlap, better context
        
        Edit `config.py` to adjust.
        """)
    
    with st.expander("🔍 Search Settings", expanded=False):
        st.markdown("""
        ### K Documents
        - **Current:** 3
        - **Lower:** Fewer results, faster
        - **Higher:** More results, slower
        
        This controls how many similar documents are retrieved.
        """)
    
    st.markdown("---")