import os
from llama_index.core import (
    VectorStoreIndex,
    SimpleDirectoryReader,
    StorageContext,
    load_index_from_storage
)
from llama_index.core.node_parser import SentenceSplitter
from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.core.settings import Settings

from app.config import DATA_DIR, INDEX_DIR, TOP_K, CHUNK_SIZE, CHUNK_OVERLAP

Settings.embed_model = OpenAIEmbedding()
Settings.node_parser = SentenceSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP
)

def build_index():
    documents = SimpleDirectoryReader(DATA_DIR).load_data()
    index = VectorStoreIndex.from_documents(documents)
    index.storage_context.persist(persist_dir=INDEX_DIR)
    return index

def load_index():
    if not os.path.exists(INDEX_DIR):
        return build_index()

    storage_context = StorageContext.from_defaults(persist_dir=INDEX_DIR)
    return load_index_from_storage(storage_context)

class LegalRAG:
    def __init__(self):
        self.index = load_index()
        self.query_engine = self.index.as_query_engine(
            similarity_top_k=TOP_K,
            response_mode="compact"
        )

    def query(self, user_query: str):
        response = self.query_engine.query(user_query)

        sources = []
        if hasattr(response, "source_nodes"):
            for node in response.source_nodes:
                sources.append({
                    "text": node.node.text,
                    "metadata": node.node.metadata
                })

        return {
            "answer": str(response),
            "sources": sources
        }
