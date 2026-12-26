RAG -

Ingestion - (Parse>Chunking>Vector Embeddings>Vector Storage)

Breaking your data into parts, and then embedding it to a vector representation.

Types:

fixed - fixed limit(words, paras etc) it cuts info
recursive - i will take one para in for a single chunk
llm - passing the info to llm, and asking where to chunks
ast - code application

Why vector storage, why embedding?

- similar docs retrieval
- query based similar retrival etc
