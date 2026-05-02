import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

TOP_K = 5
CHUNK_SIZE = 512
CHUNK_OVERLAP = 50

DATA_DIR = "data/documents"
INDEX_DIR = "index_storage"
