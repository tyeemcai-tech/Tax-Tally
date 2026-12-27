# When an answer is wrong
1. Look in data/app.db, table rag_logs: query, chunks, scores, answer, error.
2. Text missing or garbled: src/ingestion/parse.py
3. Sentence cut: src/ingestion/chunk.py, then scripts.reindex
4. Right chunk not retrieved: src/retrieval/
5. Right chunk, wrong answer: prompts/ (copy to answer_v2 and change settings.yaml)
