from langchain_core.documents import Document
from rag_engine.vector_store import vector_store

def ingest_test_document():
    test_doc = Document(
        page_content="El próximo partido del Real Madrid de fútbol es contra el Elche el domingo 23 de noviembre a las 21:00.",
        metadata={"source": "test_manual"}
    )

    ids = vector_store.add_documents([test_doc])