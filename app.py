import streamlit as st
from PyPDF2 import PdfReader
import pandas as pd
from datetime import datetime
import asyncio
import time

# Corrected imports for LangChain v1.0+
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Handle async event loop for Streamlit
try:
    asyncio.get_running_loop()
except RuntimeError:
    asyncio.set_event_loop(asyncio.new_event_loop())

# Configure page
st.set_page_config(
    page_title="📚 AI PDF Chatbot - Production",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Advanced CSS with real icons and professional styling
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&family=Fira+Code:wght@400;500;600&display=swap');
    
    :root {
        --primary: #667eea;
        --secondary: #764ba2;
        --accent: #e94560;
        --success: #4caf50;
        --warning: #ff9800;
        --danger: #f44336;
        --info: #2196f3;
        --dark: #1a1a2e;
        --light: #f5f7fa;
    }
    
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    html, body, [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        font-family: 'Poppins', sans-serif;
    }
    
    [data-testid="stMainBlockContainer"] {
        background: #f5f7fa;
        border-radius: 20px;
        margin: 20px;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.15);
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
        border-right: 4px solid #e94560;
    }
    
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: white;
    }
    
    /* Header Styling */
    .header-banner {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 60px 40px;
        border-radius: 20px;
        color: white;
        text-align: center;
        box-shadow: 0 20px 60px rgba(102, 126, 234, 0.3);
        margin-bottom: 30px;
        position: relative;
        overflow: hidden;
    }
    
    .header-banner::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -10%;
        width: 500px;
        height: 500px;
        background: radial-gradient(circle, rgba(255, 255, 255, 0.15) 0%, transparent 70%);
        border-radius: 50%;
    }
    
    .header-banner h1 {
        font-size: 3.5rem;
        font-weight: 700;
        margin-bottom: 10px;
        position: relative;
        z-index: 1;
        text-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
    }
    
    .header-banner p {
        font-size: 1.2rem;
        opacity: 0.95;
        margin-bottom: 20px;
        position: relative;
        z-index: 1;
    }
    
    /* Feature Grid */
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 15px;
        margin-top: 20px;
        position: relative;
        z-index: 1;
    }
    
    .feature-item {
        background: rgba(255, 255, 255, 0.15);
        padding: 12px 20px;
        border-radius: 10px;
        font-size: 13px;
        font-weight: 600;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        transition: all 0.3s ease;
    }
    
    .feature-item:hover {
        background: rgba(255, 255, 255, 0.25);
        transform: translateY(-2px);
    }
    
    /* Chat Messages */
    .chat-bubble {
        padding: 16px 20px;
        margin-bottom: 16px;
        border-radius: 15px;
        animation: slideIn 0.3s ease;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    }
    
    .chat-bubble.user {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin-left: 40px;
        text-align: right;
        border-bottom-right-radius: 0;
    }
    
    .chat-bubble.assistant {
        background: linear-gradient(135deg, #f5f7fa 0%, #e0e7ff 100%);
        color: #1a1a2e;
        margin-right: 40px;
        border-bottom-left-radius: 0;
        border: 1px solid rgba(102, 126, 234, 0.2);
    }
    
    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Cards */
    .stat-card {
        background: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
        border-left: 5px solid #e94560;
    }
    
    .stat-label {
        font-size: 12px;
        color: #7a8899;
        font-weight: 600;
        text-transform: uppercase;
        margin-bottom: 10px;
    }
    
    .stat-value {
        font-size: 32px;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 25px !important;
        padding: 12px 24px !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4) !important;
    }
    
    /* Text Input */
    .stTextInput > div > div > input {
        border-radius: 20px !important;
        border: 2px solid #e0e0e0 !important;
        padding: 12px 20px !important;
        font-size: 14px !important;
        transition: all 0.3s ease !important;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea !important;
        box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.1) !important;
    }
    
    /* Alerts */
    .stAlert {
        border-radius: 15px !important;
        border-left: 5px solid !important;
        padding: 16px 20px !important;
    }
    
    /* Icons */
    .icon-large {
        font-size: 48px;
        margin: 20px 0;
    }
    
    .icon-medium {
        font-size: 32px;
        margin: 10px 0;
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .header-banner h1 {
            font-size: 2rem;
        }
        
        .chat-bubble.user {
            margin-left: 0;
        }
        
        .chat-bubble.assistant {
            margin-right: 0;
        }
        
        .feature-grid {
            grid-template-columns: 1fr;
        }
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)


def get_pdf_text(pdf_docs):
    """Extract text from PDF files"""
    text = ""
    for pdf in pdf_docs:
        try:
            pdf_reader = PdfReader(pdf)
            for page in pdf_reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted
        except Exception as e:
            st.error(f"❌ Error reading {pdf.name}: {str(e)}")
            raise
    return text


def get_text_chunks(text, chunk_size=1000, chunk_overlap=200):
    """Split text into chunks"""
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", " ", ""]
    )
    chunks = text_splitter.split_text(text)
    return chunks


def get_vector_store(text_chunks):
    """Create and save FAISS vector store"""
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vector_store = FAISS.from_texts(text_chunks, embedding=embeddings)
    vector_store.save_local("faiss_index")
    return vector_store


def get_conversational_chain(api_key):
    """Create conversational chain"""
    prompt_template = """
    You are an expert AI assistant specialized in document analysis and Q&A.
    
    📄 Document Context:
    {context}
    
    ❓ User Question: {question}
    
    ✅ Guidelines:
    - Answer based ONLY on the provided context
    - If not in context, say: "This information is not available in the document"
    - Be detailed and accurate
    - Use formatting for clarity
    
    Answer:
    """
    
    model = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",
        temperature=0.7,
        google_api_key=api_key
    )
    
    prompt = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "question"]
    )
    
    chain = prompt | model | StrOutputParser()
    return chain


def main():
    """Main application"""
    # Initialize session state
    if 'conversation_history' not in st.session_state:
        st.session_state.conversation_history = []
    if 'pdf_docs' not in st.session_state:
        st.session_state.pdf_docs = None
    if 'vector_store_loaded' not in st.session_state:
        st.session_state.vector_store_loaded = False
    
    # Sidebar
    with st.sidebar:
        st.markdown("""
        <div style='text-align: center; padding: 20px; background: linear-gradient(135deg, #e94560 0%, #f39c12 100%); border-radius: 15px; margin-bottom: 20px;'>
            <h2 style='color: white; margin: 0; font-size: 24px;'>📚 PDF Chatbot</h2>
            <p style='color: rgba(255,255,255,0.9); margin: 5px 0 0 0; font-size: 12px;'>v2.0 Production</p>
        </div>
        """, unsafe_allow_html=True)
        
        # API Key
        st.markdown("### 🔑 API Key")
        api_key = st.text_input(
            "Enter Google API Key",
            type="password",
            placeholder="Paste your API key..."
        )
        
        if api_key:
            st.success("✅ API Key loaded", icon="✅")
        else:
            st.warning("⚠️ API Key required", icon="⚠️")
        
        st.markdown("---")
        
        # PDF Upload
        st.markdown("### 📄 Upload PDFs")
        pdf_docs = st.file_uploader(
            "Select PDF files",
            accept_multiple_files=True,
            type=["pdf"]
        )
        
        if pdf_docs:
            st.success(f"✅ {len(pdf_docs)} file(s) ready", icon="✅")
            
            if st.button("🔄 Process", use_container_width=True):
                with st.spinner("Processing..."):
                    try:
                        text = get_pdf_text(pdf_docs)
                        chunks = get_text_chunks(text)
                        get_vector_store(chunks)
                        st.session_state.vector_store_loaded = True
                        st.session_state.pdf_docs = pdf_docs
                        st.success("✅ Processing complete!", icon="✅")
                        time.sleep(1)
                        st.rerun()
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}", icon="❌")
        
        st.markdown("---")
        
        # Controls
        st.markdown("### 🎮 Controls")
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🔄 Reset", use_container_width=True):
                st.session_state.conversation_history = []
                st.session_state.vector_store_loaded = False
                st.rerun()
        
        with col2:
            csv = pd.DataFrame(
                st.session_state.conversation_history,
                columns=["Q", "A", "M", "T", "P"]
            ).to_csv(index=False) if st.session_state.conversation_history else None
            
            if csv:
                st.download_button(
                    "📥 Export",
                    data=csv,
                    file_name=f"chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    use_container_width=True
                )
        
        st.markdown("---")
        
        # Stats
        st.markdown("### 📊 Stats")
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-label">💬 Messages</div>
                <div class="stat-value">{len(st.session_state.conversation_history)}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            doc_count = len(st.session_state.pdf_docs) if st.session_state.pdf_docs else 0
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-label">📄 Docs</div>
                <div class="stat-value">{doc_count}</div>
            </div>
            """, unsafe_allow_html=True)
    
    # Main content
    st.markdown("""
    <div class="header-banner">
        <h1>📚 AI PDF Chatbot</h1>
        <p>Powered by Google Gemini & LangChain</p>
        <div class="feature-grid">
            <div class="feature-item">⚡ Instant Answers</div>
            <div class="feature-item">🎯 Accurate Results</div>
            <div class="feature-item">🔒 Private & Secure</div>
            <div class="feature-item">📊 Export Ready</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    if not st.session_state.vector_store_loaded:
        st.info("🚀 **Get Started:** Upload PDFs in the sidebar and click Process", icon="🚀")
    else:
        if st.session_state.conversation_history:
            for q, a, m, t, p in st.session_state.conversation_history:
                st.markdown(f'<div class="chat-bubble user">👤 {q}</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="chat-bubble assistant">🤖 {a}</div>', unsafe_allow_html=True)
        else:
            st.info("💬 Ask your first question!", icon="💬")
    
    st.markdown("---")
    st.markdown("### 💬 Your Question")
    
    col1, col2 = st.columns([0.9, 0.1])
    
    with col1:
        user_q = st.text_input(
            "Ask anything",
            placeholder="🔍 Ask about your documents...",
            label_visibility="collapsed"
        )
    
    with col2:
        submit = st.button("🚀 Send", use_container_width=True)
    
    if submit and user_q:
        if not api_key:
            st.error("❌ API Key required", icon="❌")
        elif not st.session_state.vector_store_loaded:
            st.error("❌ Process documents first", icon="❌")
        else:
            with st.spinner("🤔 Thinking..."):
                try:
                    embeddings = HuggingFaceEmbeddings(
                        model_name="sentence-transformers/all-MiniLM-L6-v2"
                    )
                    db = FAISS.load_local(
                        "faiss_index",
                        embeddings,
                        allow_dangerous_deserialization=True
                    )
                    
                    docs = db.similarity_search(user_q, k=3)
                    context = "\n".join([doc.page_content for doc in docs])
                    
                    chain = get_conversational_chain(api_key)
                    response = chain.invoke({
                        "context": context,
                        "question": user_q
                    })
                    
                    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    pdf_names = ", ".join([p.name for p in st.session_state.pdf_docs])
                    
                    st.session_state.conversation_history.append((
                        user_q, response, "Gemini 2.0", timestamp, pdf_names
                    ))
                    
                    st.success("✅ Response generated!", icon="✅")
                    time.sleep(0.5)
                    st.rerun()
                
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}", icon="❌")


if __name__ == "__main__":
    main()