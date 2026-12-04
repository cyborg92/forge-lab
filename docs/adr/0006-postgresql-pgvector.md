# 0006. PostgreSQL with pgvector

- Status: Accepted
- Date: 2026-12-04
- Implemented: Not yet

## Context
Forge Lab stores relational data (conversations, messages, providers, documents) and vectors (chunk embeddings), and needs full-text search for conversation search and hybrid retrieval.

## Decision
PostgreSQL 16 with the pgvector extension, run in Docker Compose for development. SQLAlchemy 2 (async) and Alembic for access and migrations. Full-text search uses Postgres `tsvector`.

## Consequences
- One store for rows, vectors and full-text: retrieval can filter by document, join metadata, and fuse keyword and vector rankings in SQL.
- Transactions cover a document and its chunks together.
- A heavy dependency for a single-user desktop app, which needs a running server process.

## Alternatives considered
**SQLite with a vector extension:** far lighter to ship and a strong desktop candidate, with weaker concurrency and a less mature vector index. **A dedicated vector database (Chroma, Qdrant):** a second store to keep consistent, for no scale benefit here.

## Revisit when
Desktop packaging starts. If bundling PostgreSQL is impractical, evaluate SQLite with a vector extension behind the same repository interfaces.
