Project Structure

rag_pdf_chatbot/
├── app.py # Main Streamlit application
├── requirements.txt # Python dependencies
├── .env.example # Environment variables template
├── .gitignore # Git ignore rules
├── README.md # Project documentation
├── config.py # Configuration settings
├── utils/
│ ├── init.py
│ ├── pdf_processor.py # PDF processing functions
│ ├── embeddings.py # Embeddings handling
│ └── chains.py # Chain construction
├── models/
│ ├── init.py
│ └── chat_model.py # LLM model wrapper
├── pages/
│ ├── init.py
│ ├── chat.py # Chat page
│ └── history.py # Conversation history page
├── data/
│ ├── faiss_index/ # Vector store (auto-generated)
│ └── conversations/ # Saved conversations
├── public/ # Static assets
│ ├── favicon.ico
│ └── logo.png
└── tests/
├── init.py
└── test_app.py