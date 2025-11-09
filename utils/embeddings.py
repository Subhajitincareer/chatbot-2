# utils/embeddings.py - Embeddings handling

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from config import EMBEDDING_MODEL, VECTOR_STORE_PATH, ALLOW_DANGEROUS_DESERIALIZATION


def get_embeddings():
    """
    Initialize HuggingFace embeddings.
    
    Returns:
        HuggingFaceEmbeddings: Initialized embeddings model
    """
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )
    return embeddings


def create_vector_store(text_chunks):
    """
    Create and save FAISS vector store from text chunks.
    
    Args:
        text_chunks: List of text chunks
        
    Returns:
        FAISS: Vector store object
    """
    embeddings = get_embeddings()
    vector_store = FAISS.from_texts(text_chunks, embedding=embeddings)
    vector_store.save_local(VECTOR_STORE_PATH)
    return vector_store


def load_vector_store():
    """
    Load existing FAISS vector store.
    
    Returns:
        FAISS: Loaded vector store
        
    Raises:
        FileNotFoundError: If vector store doesn't exist
    """
    embeddings = get_embeddings()
    vector_store = FAISS.load_local(
        VECTOR_STORE_PATH,
        embeddings,
        allow_dangerous_deserialization=ALLOW_DANGEROUS_DESERIALIZATION
    )
    return vector_store


def search_similar_docs(vector_store, query, k=3):
    """
    Search for similar documents in vector store.
    
    Args:
        vector_store: FAISS vector store
        query: Search query
        k: Number of documents to return
        
    Returns:
        list: List of similar documents
    """
    docs = vector_store.similarity_search(query, k=k)
    return doc