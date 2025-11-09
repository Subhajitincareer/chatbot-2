# utils/chains.py - LangChain chain construction

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from config import MODEL_NAME, MODEL_TEMPERATURE


def create_qa_chain(api_key):
    """
    Create a question-answering chain using LangChain v1.0+ LCEL syntax.
    
    Args:
        api_key: Google API key
        
    Returns:
        Runnable: QA chain object
    """
    prompt_template = """
    You are a helpful AI assistant specialized in answering questions based on provided documents.
    
    Context from the document:
    {context}
    
    User Question: {question}
    
    Instructions:
    - Answer the question as detailed as possible based on the provided context
    - If the answer is not available in the context, clearly state "This information is not available in the provided document"
    - Do not provide information from outside the context
    - If the question is unclear, ask for clarification
    - Provide citations to relevant parts of the document when possible
    
    Answer:
    """
    
    model = ChatGoogleGenerativeAI(
        model=MODEL_NAME,
        temperature=MODEL_TEMPERATURE,
        google_api_key=api_key
    )
    
    prompt = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "question"]
    )
    
    # Use LCEL (LangChain Expression Language) - v1.0+ syntax
    chain = prompt | model | StrOutputParser()
    
    return chain


def generate_response(chain, context, question):
    """
    Generate a response using the QA chain.
    
    Args:
        chain: QA chain object
        context: Document context
        question: User question
        
    Returns:
        str: Generated response
    """
    response = chain.invoke({
        "context": context,
        "question": question
    })
    return response