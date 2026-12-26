# RAG (Retrieval-Augmented Generation)

[Week 9 lecture slides](https://drive.google.com/file/d/1iXEJe4LTdjKIuudECf8szyciiqnooCZW/view) · Ingestion (4–7) · Retrieval (8–10) · Full pipeline (11)

An LLM may have outdated information or no access to our private docs. It can still give a confident answer. RAG lets us **retrieve relevant passages**, **add them to the prompt** and **generate an answer using that evidence**.

- **Ingestion** happens when we add or update documents. What should we store so we can find it later?
- **Retrieval** happens when a user asks a question. Which passages actually help answer it?

## 1. Ingestion

`Documents → Parse → Chunk → Add context → Embed → Store`

### Parse the document

Extract the content while preserving its structure. If a PDF parser separates a revenue figure from its quarter in a table, the embedding model may never see the relationship between them.

- **PDF** — keep table rows, columns and their labels together.
- **Word** — preserve headings and metadata.
- **HTML** — remove repeated navigation links and footers.

Tools from class include Unstructured.io for mixed file types, LlamaParse for complex PDFs and tables, and Docling for structure-aware parsing.

### Chunk the text

A chunk is a piece of a document we can search for independently. Small chunks make it easier to locate a specific fact. Larger chunks preserve more surrounding context.

| Strategy | How it works |
| --- | --- |
| Fixed-size | Split every N tokens. Repeat a few tokens across adjacent chunks to reduce context loss. A cut can still split a sentence. |
| Recursive | Try paragraph boundaries first. If a paragraph is too long, split by sentence, then by character if needed. |
| Structure-aware | Use headings and sections to keep related content together. |
| AST-based | Use the code's Abstract Syntax Tree to split at boundaries such as functions or classes. |
| Parent-child | Embed small child chunks. When a child matches, fetch its larger parent section for context. |

**Extra from my original notes** — An LLM can also suggest where to split the text based on changes in topic.

### Add context before embedding

Imagine finding this sentence on its own.

> Revenue grew by 3%.

Which company? Which quarter? The answer was in the heading we left behind. With **contextual retrieval**, we add a short description from the surrounding document before indexing the chunk.

> ACME Corp, Q2 2023 SEC filing. Previous quarter revenue was $314 million. Revenue grew by 3%.

Now a search for ACME's Q2 2023 revenue growth can match the company, period and fact together. We do this once during ingestion and reuse it across questions.

### Why embeddings and vector storage?

An **embedding model** converts text into a list of numbers called a vector. Texts with similar meanings tend to have nearby vectors. This lets us search for related ideas even when the wording differs.

For each chunk, store its **vector** for similarity search, **text** for the LLM and **metadata** such as source, page and date for filters and citations. Keep the text searchable by keyword too if using hybrid search.

A vector index can use **ANN (Approximate Nearest Neighbor)** to quickly find likely matches. **Top-k** means the k highest-ranked results.

- Embedding providers include OpenAI, Cohere and Jina.
- For experiments, try Chroma or the FAISS vector search library.
- Other storage options include Pinecone, Weaviate, Qdrant and PostgreSQL with pgvector.

## 2. Retrieval

`Question → Transform query → Filter → Hybrid search → Rerank → Compress`

Suppose we just discussed ACME's Q2 2023 filing. The user asks **“How much did it grow that quarter?”**

### Make the query easier to search

| Technique | What we do |
| --- | --- |
| Rewriting | Use chat history to form a standalone question like “How much did ACME's revenue grow in Q2 2023?” |
| Multi-query | Search 3–5 phrasings, such as “revenue growth” and “change in sales”, then remove duplicate results. This helps find passages a single query might miss. |
| HyDE | Generate a hypothetical answer and embed it to find similar real passages. The hypothetical answer is only a search aid. |
| Step-back prompting | Ask a broader question first, such as “What did ACME report in Q2 2023?”, to find background information. |

These are options. For this follow-up, rewriting resolves what “it” and “that quarter” refer to.

### Filter and run hybrid search

**Metadata filtering** works like SQL's `WHERE`. If the company and reporting period are known, narrow the search to matching records first.

```python
filters = {"company": "ACME", "year": 2023, "quarter": "Q2"}
```

Hybrid search combines two rankings.

- **Semantic search (dense)** embeds the query with a model compatible with the stored vectors. It can match “car” with “automobile”.
- **Keyword search (sparse, BM25)** scores matches on specific terms. It's useful for names, product codes and ticket IDs like `JIRA-2847`.

**Reciprocal Rank Fusion (RRF)** merges the lists using each chunk's position in each list. A chunk near the top of both gets a strong combined score, even when the two search engines use different scoring scales.

### Rerank the candidates

Why search twice? We want to scan many documents quickly and then inspect the best candidates closely.

1. **First pass (bi-encoder)** — The dense search model encodes the question and chunks separately, so we can reuse the stored chunk vectors. The first retrieval pass might return 50–100 candidates.
2. **Second pass (cross-encoder)** — Score each question and candidate together. A passage about ACME's revenue growth should rank above one about its expenses. Keep the best few, for example the top 5.

### Compress the context

**Reranking decides which passages to keep. Compression decides which parts of those passages to keep.** An LLM can extract the relevant lines and leave out unrelated details.

For the ACME question, keep the company, quarter, growth percentage and source. The previous quarter's dollar amount isn't needed to answer a percentage question.

### Hand off to generation

Label each passage with its source and page when available. Ask the LLM to answer using only those passages, cite the evidence and say when the context is insufficient.

> ACME's revenue grew by 3% in Q2 2023. (Source — ACME Corp, Q2 2023 SEC filing, lecture example.)

## Quick revision

- **Contextual retrieval** adds missing context before indexing. **Contextual compression** removes irrelevant details after retrieval.
- If a table loses its labels, check parsing. If a fact gets separated from its heading, check chunking or add context.
- If an exact ID is missing from results, try BM25. If the right passage appears in the top 50 but misses the top 5, check reranking.

**Class exercise** — Index the same docs with fixed-size and recursive chunking. Ask the same questions and compare whether the correct passage appears in the top 5 and whether the answer is supported by that passage.
