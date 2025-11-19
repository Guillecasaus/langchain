from rag_engine.vector_store import retriever
from rag_engine.ingest import ingest_test_document

def test_search():
    print("Insertando documento...")
    ingest_test_document()

    print("Realizando búsqueda...")
    results = retriever._get_relevant_documents("¿Cuándo es el próximo partido del Real Madrid?")

    for i, doc in enumerate(results, 1):
        print(f"\nResultado {i}:")
        print(f"Contenido: {doc.page_content}")
        print(f"Metadatos: {doc.metadata}")

if __name__ == "__main__":
    test_search()