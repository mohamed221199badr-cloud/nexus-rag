# Nexus RAG

Nexus RAG is a project to build a reusable, domain-agnostic retrieval-augmented generation (RAG) engine that other applications can plug into. The goal is to let an application provide its own documents and get answers grounded in relevant passages from those documents.

The engine will handle document ingestion, indexing, retrieval, and answer generation. The host application will decide who can access which documents and own the user interface, business rules, and workflows. Nexus RAG will not be a standalone chatbot or encode rules for any one domain.

The repository is being rebuilt from scratch. The book and the code will grow together, one chapter at a time. The engine described above is the goal, not an implementation available in this branch today.
