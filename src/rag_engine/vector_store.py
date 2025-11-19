from langchain_community.vectorstores import SupabaseVectorStore
from db.supabase_client import supabase
from rag_engine.embeddings import embeddings

TABLE_NAME = "documents" 
QUERY_NAME = "match_documents"

vector_store = SupabaseVectorStore(
    client=supabase,
    embedding=embeddings,
    table_name=TABLE_NAME,
    query_name=QUERY_NAME
)

retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 4}
)
