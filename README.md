# Legal RAG System

## Setup
```bash
pip install -r requirements.txt
```

## Run
```bash
uvicorn app.main:app --reload
```

## Test
POST /query
{
  "query": "What is a termination clause?"
}
